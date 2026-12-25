using System.Globalization;

namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        CultureInfo.CurrentCulture = new CultureInfo("ro-RO"); // ca pe un Windows cu setări românești
        double price = 12.35;

        Console.WriteLine(price);
        Console.WriteLine(price.ToString(CultureInfo.InvariantCulture));
        Console.WriteLine(double.Parse("12.35")); // punctul este separatorul miilor
        Console.WriteLine(double.Parse("12.35", CultureInfo.InvariantCulture));
    }
}
// #endregion
