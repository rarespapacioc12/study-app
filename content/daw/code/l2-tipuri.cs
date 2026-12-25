namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        // TIPURILE DE DATE
        int nr = 100;
        string str = "Acesta este un text";
        double d = 12.35;
        char c = 'a';
        bool b = true;
        object obj = 100;

        Console.WriteLine("Numarul este " + nr);
        Console.WriteLine("Stringul este: " + str);
        Console.WriteLine("Numarul in virgula mobila este: " + d);
        Console.WriteLine("Caracterul este: " + c);
        Console.WriteLine("Valoarea de adevar este: " + b);
        Console.WriteLine("Obiectul este: " + obj);

        // INTERPOLAREA: $ în fața șirului, expresii între acolade
        Console.WriteLine($"Numarul este {nr}");
        Console.WriteLine($"Stringul este: {str}");
        Console.WriteLine($"Dublul numarului este: {nr * 2}");

        // VAR: tipul este dedus de compilator din valoarea inițială
        var count = 10;
        var message = "Acesta este un text";
        Console.WriteLine(count.GetType());
        Console.WriteLine(message.GetType());
        // count = "zece";   // CS0029: count este de tip int
    }
}
// #endregion
