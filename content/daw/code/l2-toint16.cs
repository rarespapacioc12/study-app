namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine($"Int16: {short.MinValue} ... {short.MaxValue}, {sizeof(short)} octeti");
        Console.WriteLine($"Int32: {int.MinValue} ... {int.MaxValue}, {sizeof(int)} octeti");
        Console.WriteLine($"Int64: {long.MinValue} ... {long.MaxValue}, {sizeof(long)} octeti");

        short varsta = Convert.ToInt16("20"); // încape
        Console.WriteLine(varsta);

        try
        {
            short prea = Convert.ToInt16(40000); // peste 32767
            Console.WriteLine(prea);
        }
        catch (OverflowException ex)
        {
            Console.WriteLine(ex.Message);
        }
    }
}
// #endregion
