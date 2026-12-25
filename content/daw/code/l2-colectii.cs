namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        // ARRAY
        int[] n = new int[10];
        for (int i = 0; i < 10; i++)
        {
            n[i] = i + 1;
        }
        for (int i = 0; i < 10; i++)
        {
            Console.WriteLine("Element[{0}] = {1}", i, n[i]);
        }

        int[] v = [12, 53, 8, 73, 2];
        Console.WriteLine("Numarul de elemente este: " + v.Length);
        foreach (int x in v)
        {
            Console.WriteLine(x);
        }

        // LIST<T>
        List<int> numbers = [1, 2, 3];
        numbers.Add(4);
        Console.WriteLine($"Lista are {numbers.Count} elemente");
        foreach (int number in numbers)
        {
            Console.WriteLine(number);
        }

        // DICTIONARY<TKey, TValue>
        Dictionary<string, int> stock = new Dictionary<string, int>();
        stock["Laptop"] = 5;
        stock["Mouse"] = 20;
        stock["Laptop"] = 4; // cheia există, deci valoarea se înlocuiește
        Console.WriteLine(stock["Laptop"]);
        Console.WriteLine(stock.ContainsKey("Tastatura"));
        foreach (KeyValuePair<string, int> item in stock)
        {
            Console.WriteLine($"{item.Key}: {item.Value}");
        }
    }
}
// #endregion
