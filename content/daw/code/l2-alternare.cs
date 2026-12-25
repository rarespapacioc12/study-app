namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        Console.Write("n = ");
        if (!int.TryParse(Console.ReadLine(), out int n) || n < 1 || n > 100)
        {
            Console.WriteLine("n trebuie sa fie un numar intreg intre 1 si 100");
            return;
        }

        int[] v = new int[n];
        for (int i = 0; i < n; i++)
        {
            Console.Write($"V[{i}] = ");
            if (!int.TryParse(Console.ReadLine(), out v[i]) || v[i] < 0)
            {
                Console.WriteLine("Elementele trebuie sa fie numere naturale");
                return;
            }
        }

        bool alternate = true;
        for (int i = 0; i < n - 1; i++) // ultima pereche: n-2 și n-1
        {
            if (v[i] % 2 == v[i + 1] % 2)
            {
                alternate = false; // o pereche cu aceeași paritate este suficientă
                break;
            }
        }

        Console.WriteLine(alternate
            ? "Da, oricare doua elemente alaturate au paritate diferita"
            : "Nu, exista doua elemente alaturate cu aceeasi paritate");
    }
}
// #endregion
