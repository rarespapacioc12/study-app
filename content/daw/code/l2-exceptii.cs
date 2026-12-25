namespace Laborator2;

// #region solutie
class Program
{
    static int Divide(int a, int b)
    {
        if (b == 0)
        {
            throw new ArgumentException("Impartitorul nu poate fi 0");
        }
        return a / b;
    }

    static void Main(string[] args)
    {
        // TRY, CATCH, FINALLY
        string input = "abc";
        try
        {
            int parsedValue = int.Parse(input);
            Console.WriteLine("Valoarea este: " + parsedValue);
        }
        catch (FormatException ex)
        {
            Console.WriteLine("Format invalid: " + ex.Message);
        }
        catch (Exception ex)
        {
            Console.WriteLine("Alta eroare: " + ex.Message);
        }
        finally
        {
            Console.WriteLine("Conversia s-a incheiat");
        }

        // THROW: excepția pornește din Divide și este tratată aici
        try
        {
            Console.WriteLine(Divide(10, 2));
            Console.WriteLine(Divide(10, 0));
        }
        catch (ArgumentException ex)
        {
            Console.WriteLine("Eroare: " + ex.Message);
        }
    }
}
// #endregion
