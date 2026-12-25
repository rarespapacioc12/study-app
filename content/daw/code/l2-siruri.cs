namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        string title = "  Workshop ASP.NET Core  ";
        string clean = title.Trim(); // title rămâne neschimbat

        Console.WriteLine($"[{clean}]");
        Console.WriteLine(clean.Length);
        Console.WriteLine(clean.ToUpper());
        Console.WriteLine(clean.Contains("ASP.NET"));
        Console.WriteLine(clean.StartsWith("Work"));
        Console.WriteLine(clean.Replace("Workshop", "Curs"));
        Console.WriteLine(string.IsNullOrWhiteSpace("   "));
        Console.WriteLine("online".Equals("Online", StringComparison.OrdinalIgnoreCase));
    }
}
// #endregion
