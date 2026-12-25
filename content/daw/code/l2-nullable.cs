namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        // TIPURI VALOARE NULLABLE
        int? num1 = null;
        int? num2 = 45;
        Console.WriteLine("Valorile sunt: {0}, {1}", num1, num2);

        // TIPURI REFERINȚĂ NULLABLE: ReadLine întoarce string?
        string? line = Console.ReadLine();
        if (line == null)
        {
            Console.WriteLine("Nu s-a citit nicio linie");
        }
        else
        {
            Console.WriteLine("S-a citit: " + line);
        }

        // OPERATORI PENTRU NULL
        string? name = null;
        string displayName = name ?? "Anonim";
        Console.WriteLine(displayName);

        int? length = name?.Length;
        Console.WriteLine(length ?? 0);

        if (name is null)
        {
            Console.WriteLine("Numele nu a fost completat");
        }
    }
}
// #endregion
