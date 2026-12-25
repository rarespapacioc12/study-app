namespace Laborator2;

// #region solutie
class Program
{
    static void CheckPalindrome(int n)
    {
        if (n < 0)
        {
            Console.WriteLine($"Numarul {n} nu este palindrom"); // semnul apare doar la început
            return;
        }

        int rest = n;
        long reversed = 0; // long: inversul unui int poate depăși int
        while (rest > 0)
        {
            reversed = reversed * 10 + rest % 10; // adaugă ultima cifră
            rest /= 10;                           // și o elimină
        }

        if (reversed == n)
        {
            Console.WriteLine($"Numarul {n} este palindrom");
        }
        else
        {
            Console.WriteLine($"Numarul {n} nu este palindrom");
        }
    }

    static void Main(string[] args)
    {
        Console.Write("n = ");
        if (!int.TryParse(Console.ReadLine(), out int n))
        {
            Console.WriteLine("Nu ati introdus un numar intreg valid");
            return;
        }

        CheckPalindrome(n);
    }
}
// #endregion
