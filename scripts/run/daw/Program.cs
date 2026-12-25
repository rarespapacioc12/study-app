// Compilează și rulează fragmentele C#, Razor și EF Core din verificări. Intrare: JSON [{decl, expr}]; ieșire: JSON [text].
using System.Collections.Concurrent;
using System.Globalization;
using System.Reflection;
using System.Runtime.Loader;
using System.Text;
using System.Text.Json;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;

CultureInfo.DefaultThreadCurrentCulture = CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
CultureInfo.DefaultThreadCurrentUICulture = CultureInfo.CurrentUICulture = CultureInfo.GetCultureInfo("en-US");
var stdout = Console.Out;
Console.SetOut(new Iesire()); Console.SetError(new Iesire()); Console.SetIn(new Intrare());
var items = JsonSerializer.Deserialize<List<Item>>(File.ReadAllText(args[0]), new JsonSerializerOptions(JsonSerializerDefaults.Web))!;
var refs = Host.Referinte(); var results = new string[items.Count];
await Parallel.ForEachAsync(Enumerable.Range(0, items.Count), new ParallelOptions { MaxDegreeOfParallelism = Math.Min(6, Environment.ProcessorCount) },
    async (i, _) => results[i] = await Host.Ruleaza(items[i], i, refs));
File.WriteAllText(args[1], JsonSerializer.Serialize(results));
Environment.Exit(0);

record Item(string? Decl, string Expr);

static class Flux { public static readonly AsyncLocal<StringBuilder?> Out = new(); public static readonly AsyncLocal<TextReader?> In = new(); }
class Iesire : TextWriter
{
    public override Encoding Encoding => Encoding.UTF8;
    public override void Write(char c) { var b = Flux.Out.Value; if (b != null) lock (b) { if (b.Length < 200_000) b.Append(c); else throw new Exception("ieșire prea mare"); } }
}
class Intrare : TextReader { public override int Read() => Flux.In.Value?.Read() ?? -1; public override int Peek() => Flux.In.Value?.Peek() ?? -1; public override string? ReadLine() => Flux.In.Value?.ReadLine(); }

static class Host
{
    public static List<MetadataReference> Referinte() =>
        ((string)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES")!).Split(Path.PathSeparator).Select(p => (MetadataReference)MetadataReference.CreateFromFile(p)).ToList();

    const string Usings = """
        using System; using System.Collections.Generic; using System.Globalization; using System.IO; using System.Linq; using System.Net.Http; using System.Text; using System.Threading; using System.Threading.Tasks;
        using System.ComponentModel.DataAnnotations; using System.ComponentModel.DataAnnotations.Schema; using System.Security.Claims; using System.Text.Json; using System.Text.Json.Serialization;
        using Microsoft.AspNetCore.Authorization; using Microsoft.AspNetCore.Builder; using Microsoft.AspNetCore.Http; using Microsoft.AspNetCore.Identity; using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
        using Microsoft.AspNetCore.Mvc; using Microsoft.AspNetCore.Mvc.ModelBinding; using Microsoft.AspNetCore.Mvc.Rendering; using Microsoft.EntityFrameworkCore; using Microsoft.Extensions.DependencyInjection; using Microsoft.Extensions.Configuration; using Microsoft.Extensions.Hosting;
        """;

    public static async Task<string> Ruleaza(Item item, int nr, List<MetadataReference> refs)
    {
        // „//@ Views/Home/Index.cshtml” începe un fișier Razor; „//@avertismente” cere și avertismentele compilatorului; „//@simplu” compilează codul exact așa cum este.
        var parti = System.Text.RegularExpressions.Regex.Split((item.Decl ?? "").Replace("\r", ""), @"^//@ (\S+)[ \t]*\n", System.Text.RegularExpressions.RegexOptions.Multiline);
        var views = new Dictionary<string, string>();
        for (int i = 1; i + 1 < parti.Length; i += 2) views[parti[i]] = parti[i + 1];
        bool avert = parti[0].Contains("//@avertismente"), simplu = parti[0].Contains("//@simplu");
        var opt = new CSharpParseOptions(LanguageVersion.Latest);
        var linii = parti[0].Split('\n');
        int k = 0; while (k < linii.Length && (linii[k].Trim() == "" || linii[k].TrimStart().StartsWith("//") || System.Text.RegularExpressions.Regex.IsMatch(linii[k], @"^\s*using\s[^(=]*(=[^;]*)?;"))) k++;
        var trees = simplu
            ? new[] { CSharpSyntaxTree.ParseText(parti[0], opt), CSharpSyntaxTree.ParseText("global using System; global using System.IO; global using System.Linq; global using System.Collections.Generic; global using System.Net.Http; global using System.Threading; global using System.Threading.Tasks;", opt) }
            : new[] { CSharpSyntaxTree.ParseText("#nullable enable\n" + Usings + string.Join('\n', linii[..k]) + "\n#line 1 \"decl\"\n" + string.Join('\n', linii[k..])
                + "\n#line hidden\npublic static class Prog { public static async Task Main() { await Task.CompletedTask;\n#line 1 \"expr\"\n" + item.Expr + "\n#line hidden\n} }", opt, "p.cs", Encoding.UTF8) };
        var comp = CSharpCompilation.Create($"verif{nr}", trees, refs, new CSharpCompilationOptions(simplu ? OutputKind.ConsoleApplication : OutputKind.DynamicallyLinkedLibrary, nullableContextOptions: NullableContextOptions.Enable, allowUnsafe: false));
        var dir = Path.Combine(Path.GetTempPath(), $"verif-{Environment.ProcessId}"); Directory.CreateDirectory(dir);
        var dll = Path.Combine(dir, $"verif{nr}.dll");
        var emit = comp.Emit(dll);
        var ies = new StringBuilder();
        string Linie(Diagnostic d) => $"{(d.Severity == DiagnosticSeverity.Error ? "error" : "warning")} {d.Id}: {d.GetMessage(CultureInfo.GetCultureInfo("en-US"))}";
        if (!emit.Success) return string.Join("\n", emit.Diagnostics.Where(d => d.Severity == DiagnosticSeverity.Error).Select(Linie).Distinct());
        if (avert) foreach (var l in emit.Diagnostics.Where(d => d.Severity == DiagnosticSeverity.Warning && d.Id is not "CS8019" and not "CS1701" and not "CS1702").Select(Linie).Distinct()) ies.AppendLine(l);
        var run = Task.Run(async () =>
        {
            Flux.Out.Value = ies; Flux.In.Value = new StringReader(simplu ? item.Expr : ""); Web.Fisiere.Value = views; Web.Dll.Value = dll;
            CultureInfo.CurrentCulture = CultureInfo.InvariantCulture; CultureInfo.CurrentUICulture = CultureInfo.GetCultureInfo("en-US");
            try
            {
                var asm = AssemblyLoadContext.Default.LoadFromAssemblyPath(dll);
                object? r = simplu ? asm.EntryPoint!.Invoke(null, asm.EntryPoint.GetParameters().Length == 0 ? null : [Array.Empty<string>()]) : asm.GetType("Prog")!.GetMethod("Main")!.Invoke(null, null);
                if (r is Task t) await t;
            }
            catch (Exception e)
            {
                while (e is TargetInvocationException && e.InnerException != null) e = e.InnerException;
                ies.Append($"\nexception {e.GetType().Name}: {e.Message}");
                if (e.InnerException != null) ies.Append($"\ninner {e.InnerException.GetType().Name}: {e.InnerException.Message}");
            }
        });
        if (await Task.WhenAny(run, Task.Delay(40_000)) != run) { lock (ies) ies.Append("\ntimp depășit"); }
        lock (ies) return ies.ToString();
    }
}
