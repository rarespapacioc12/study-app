// Ajutoarele pe care le pot folosi verificările: In, Db, Web.
using System.Net;
using System.Text;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc.ApplicationParts;
using Microsoft.AspNetCore.Mvc.Razor.RuntimeCompilation;
using Microsoft.AspNetCore.TestHost;
using Microsoft.Data.Sqlite;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Infrastructure;
using Microsoft.EntityFrameworkCore.Metadata;
using Microsoft.EntityFrameworkCore.Migrations;
using Microsoft.Extensions.FileProviders;
using Microsoft.Extensions.Primitives;

/// <summary>Textul „tastat” de utilizator, citit cu Console.ReadLine.</summary>
public static class Tastatura { public static void Scrie(string text) => Flux.In.Value = new StringReader(text); }

public static class Db
{
    /// <summary>Opțiuni SQL Server fără conexiune: ToQueryString, GenerateCreateScript.</summary>
    public static DbContextOptions<T> SqlServer<T>() where T : DbContext => new DbContextOptionsBuilder<T>().UseSqlServer("Server=nefolosit").Options;
    /// <summary>Bază de date SQLite în memorie, goală, pentru rularea propriu-zisă. log: scrie comenzile SQL executate.</summary>
    public static DbContextOptions<T> Memorie<T>(bool log = false, Action<DbContextOptionsBuilder<T>>? config = null) where T : DbContext
    {
        var c = new SqliteConnection("DataSource=:memory:"); c.Open();
        var b = new DbContextOptionsBuilder<T>().UseSqlite(c);
        config?.Invoke(b);
        using (var ctx = (T)Activator.CreateInstance(typeof(T), b.Options)!) ctx.Database.EnsureCreated();
        if (log) b.LogTo(m => Console.WriteLine("SQL " + Regex.Replace(Regex.Replace(m, @"^[\s\S]*?CommandTimeout='\d+'\]", ""), @"\s+", " ").Trim()), [Microsoft.EntityFrameworkCore.Diagnostics.RelationalEventId.CommandExecuting], options: Microsoft.EntityFrameworkCore.Diagnostics.DbContextLoggerOptions.None);
        return b.Options;
    }
    /// <summary>Operațiile unei migrații de la modelul A la modelul B, apoi SQL-ul lor.</summary>
    public static string Migrare<A, B>(bool sql = false) where A : DbContext where B : DbContext
    {
        using var a = (A)Activator.CreateInstance(typeof(A), SqlServer<A>())!; using var b = (B)Activator.CreateInstance(typeof(B), SqlServer<B>())!;
        return Dif(a.GetService<IDesignTimeModel>().Model.GetRelationalModel(), b, sql);
    }
    public static string Migrare<B>(bool sql = false) where B : DbContext { using var b = (B)Activator.CreateInstance(typeof(B), SqlServer<B>())!; return Dif(null, b, sql); }
    static string Dif(Microsoft.EntityFrameworkCore.Metadata.IRelationalModel? de, DbContext b, bool sql)
    {
        var model = b.GetService<IDesignTimeModel>().Model;
        var ops = b.GetService<IMigrationsModelDiffer>().GetDifferences(de, model.GetRelationalModel());
        if (sql) return string.Join("\n", b.GetService<IMigrationsSqlGenerator>().Generate(ops, model).Select(c => c.CommandText));
        return string.Join("\n", ops.Select(o => o.GetType().Name.Replace("Operation", "") + " " + string.Join(" ", new[] { "Table", "Name" }.Select(p => o.GetType().GetProperty(p)?.GetValue(o)).Where(x => x != null))));
    }
}

/// <summary>Aplicație MVC pornită în memorie; Controller-ele vin din decl, View-urile din secțiunile „//@ Views/…”.</summary>
public sealed class Web : IAsyncDisposable
{
    internal static readonly AsyncLocal<Dictionary<string, string>?> Fisiere = new();
    internal static readonly AsyncLocal<string?> Dll = new();
    readonly WebApplication app; readonly HttpClient http; readonly CookieContainer cookies = new();
    public IServiceProvider Servicii => app.Services;
    Web(WebApplication a) { app = a; http = a.GetTestServer().CreateClient(); }

    /// <param name="servicii">înregistrări în plus, ca în prima parte din Program.cs</param>
    /// <param name="pipeline">înlocuiește partea a doua din Program.cs; implicit: UseRouting, UseAuthorization și ruta default</param>
    public static async Task<Web> Start(Action<WebApplicationBuilder>? servicii = null, Action<WebApplication>? pipeline = null, string mediu = "Production", Action<IMvcBuilder>? mvc = null)
    {
        var b = WebApplication.CreateBuilder(new WebApplicationOptions { EnvironmentName = mediu, ApplicationName = typeof(Web).Assembly.GetName().Name });
        b.WebHost.UseTestServer(); b.Logging.ClearProviders();
        var fisiere = new Dictionary<string, string>(Fisiere.Value ?? []);
        fisiere.TryAdd("Views/_ViewImports.cshtml", "@addTagHelper *, Microsoft.AspNetCore.Mvc.TagHelpers\n");
        var m = b.Services.AddControllersWithViews();
        var asm = System.Runtime.Loader.AssemblyLoadContext.Default.LoadFromAssemblyPath(Dll.Value!);
        m.PartManager.ApplicationParts.Add(new AssemblyPart(asm));
        m.AddRazorRuntimeCompilation(o => { o.FileProviders.Clear(); o.FileProviders.Add(new Memorie(fisiere)); o.AdditionalReferencePaths.Add(Dll.Value!); });
        mvc?.Invoke(m); servicii?.Invoke(b);
        var app = b.Build();
        if (pipeline != null) pipeline(app);
        else { app.UseRouting(); app.UseAuthorization(); app.MapControllerRoute("default", "{controller=Home}/{action=Index}/{id?}"); }
        await app.StartAsync();
        return new Web(app);
    }

    /// <summary>„200 text”; la redirecționare „302 → /adresa”.</summary>
    public Task<string> Get(string url) => Trimite(HttpMethod.Get, url, null);
    public Task<string> Post(string url, string formular = "") => Trimite(HttpMethod.Post, url, new StringContent(formular, Encoding.UTF8, "application/x-www-form-urlencoded"));
    public Task<string> Json(string url, string json) => Trimite(HttpMethod.Post, url, new StringContent(json, Encoding.UTF8, "application/json"));
    public async Task<string> Trimite(HttpMethod metoda, string url, HttpContent? corp, params (string, string)[] antete)
    {
        var u = new Uri(new Uri("http://localhost"), url);
        var q = new HttpRequestMessage(metoda, u) { Content = corp };
        foreach (var (k, v) in antete) q.Headers.TryAddWithoutValidation(k, v);
        if (cookies.GetCookieHeader(u) is { Length: > 0 } c) q.Headers.Add("Cookie", c);
        using var r = await http.SendAsync(q);
        if (r.Headers.TryGetValues("Set-Cookie", out var sc)) foreach (var x in sc) cookies.SetCookies(u, x.Replace("; secure", ""));
        Raspuns = r.ToString();
        if (r.Headers.Location is { } l) return $"{(int)r.StatusCode} → {(l.IsAbsoluteUri && l.Host == "localhost" ? l.PathAndQuery : l.ToString())}";
        Pagina = await r.Content.ReadAsStringAsync();
        return $"{(int)r.StatusCode} {Regex.Replace(Pagina, "(__RequestVerificationToken\"[^>]*value=\")[^\"]+", "$1TOKEN").Trim()}".Trim();
    }
    /// <summary>Ultima pagină primită, neschimbată (cu tokenul antiforgery real).</summary>
    public string Pagina { get; private set; } = "";
    /// <summary>Textul vizibil: fără taguri, cu entitățile decodificate.</summary>
    public static string Text(string html) => Regex.Replace(WebUtility.HtmlDecode(Regex.Replace(html, "<[^>]+>", " ")), @"\s+", " ").Trim();
    /// <summary>Antetele ultimului răspuns.</summary>
    public string Raspuns { get; private set; } = "";
    /// <summary>Valoarea tokenului antiforgery dintr-o pagină.</summary>
    public static string Token(string pagina) => Regex.Match(pagina, "__RequestVerificationToken\"[^>]*value=\"([^\"]+)\"").Groups[1].Value;
    public async ValueTask DisposeAsync() { await app.StopAsync(); await app.DisposeAsync(); }

    sealed class Memorie(Dictionary<string, string> f) : IFileProvider
    {
        public IFileInfo GetFileInfo(string s) { s = s.TrimStart('/'); return f.TryGetValue(s, out var t) ? new Fisier(s, t) : new NotFoundFileInfo(s); }
        public IDirectoryContents GetDirectoryContents(string s) => NotFoundDirectoryContents.Singleton;
        public IChangeToken Watch(string filter) => NullChangeToken.Singleton;
    }
    sealed class Fisier(string n, string t) : IFileInfo
    {
        readonly byte[] b = Encoding.UTF8.GetBytes(t);
        public bool Exists => true; public long Length => b.Length; public string? PhysicalPath => null; public string Name => Path.GetFileName(n);
        public DateTimeOffset LastModified => DateTimeOffset.UnixEpoch; public bool IsDirectory => false; public Stream CreateReadStream() => new MemoryStream(b);
    }
}
