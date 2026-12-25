namespace Laborator2;

class Program
{
    static void Main(string[] args)
    {
        // #region implicite
        // CONVERSIE IMPLICITĂ: compilatorul o face singur
        int nrInt = 10;
        Type tipNrInt = nrInt.GetType();
        double nrDouble = nrInt;
        Type tipNrDouble = nrDouble.GetType();

        Console.WriteLine("nrInt value: " + nrInt);
        Console.WriteLine("nrInt Type: " + tipNrInt);
        Console.WriteLine("nrDouble value: " + nrDouble);
        Console.WriteLine("nrDouble Type: " + tipNrDouble);

        // CONVERSIE EXPLICITĂ: o ceri tu; partea zecimală se pierde
        double nDouble = 25.123;
        int nInt = (int)nDouble;
        Console.WriteLine("Valoarea inainte de conversie a fost: " + nDouble);
        Console.WriteLine("Valoarea dupa conversie este: " + nInt);
        // #endregion

        // #region text
        // PARSE: din text în număr
        string st = "100";
        Type tip1 = st.GetType();
        int x = int.Parse(st);
        Type tip2 = x.GetType();
        Console.WriteLine("Valoarea initiala a fost: " + st);
        Console.WriteLine("A avut tipul: " + tip1);
        Console.WriteLine("Noua valoare dupa conversie este: " + x);
        Console.WriteLine("Valoarea dupa conversie are tipul: " + tip2);

        // TRYPARSE: fără excepție la text greșit
        string text = "";
        if (int.TryParse(text, out int number))
        {
            Console.WriteLine("Conversie reusita: " + number);
        }
        else
        {
            Console.WriteLine("Textul nu este un numar intreg valid");
        }

        // CONVERT
        int num = 25;
        Console.WriteLine("Valoare de tip int: " + num);
        string strConvert = Convert.ToString(num);
        Console.WriteLine("Valoarea dupa conversie " + strConvert);
        Console.WriteLine("Tipul dupa conversie: " + strConvert.GetType());
        double doubleConvert = Convert.ToDouble(num);
        Console.WriteLine("Valoarea dupa conversie " + doubleConvert);
        Console.WriteLine("Tipul dupa conversie: " + doubleConvert.GetType());
        // #endregion
    }
}
