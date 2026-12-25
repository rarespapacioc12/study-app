namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        // OPERATORUL TERNAR
        int nr = 10;
        string result = (nr % 2 == 0) ? "Numarul este par" : "Numarul este impar";
        Console.WriteLine(result);

        // IF, ELSE IF, ELSE
        if (nr < 0)
        {
            Console.WriteLine("negativ");
        }
        else if (nr == 0)
        {
            Console.WriteLine("zero");
        }
        else
        {
            Console.WriteLine("pozitiv");
        }

        // BUCLE
        for (int i = 1; i <= 3; i++)
        {
            Console.WriteLine($"for {i}");
        }

        int k = 3;
        while (k > 0)
        {
            Console.WriteLine($"while {k}");
            k--;
        }

        do
        {
            Console.WriteLine($"do {k}"); // se execută o dată, deși condiția este falsă
        } while (k > 0);

        // SWITCH, instrucțiune
        string op = "plus";
        int a = 6;
        int b = 3;
        switch (op)
        {
            case "plus":
                Console.WriteLine(a + b);
                break;
            case "minus":
                Console.WriteLine(a - b);
                break;
            default:
                Console.WriteLine("Operatie necunoscuta");
                break;
        }

        // SWITCH, expresie
        int total = op switch
        {
            "plus" => a + b,
            "minus" => a - b,
            _ => 0
        };
        Console.WriteLine(total);
    }
}
// #endregion
