namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine(Calculator.Add(2, 3));
        Console.WriteLine(Calculator.Add(2.5, 1.5));
        Console.WriteLine($"Numar de apeluri: {Calculator.Count}");
    }
}

public class Calculator
{
    // o singură valoare, a clasei; se modifică doar din interior
    public static int Count { get; private set; }

    public static int Add(int a, int b)
    {
        Count++;
        return a + b;
    }

    // același nume, altă listă de parametri
    public static double Add(double a, double b)
    {
        Count++;
        return a + b;
    }
}
// #endregion
