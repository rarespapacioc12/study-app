using Microsoft.AspNetCore.Mvc;

namespace Laborator3.Controllers;

public class ExamplesController : Controller
{
    // #region concatenare
    // GET /concatenare/param1/param2
    public string Concatenare(string param1, string param2)
    {
        return param1 + param2;
    }
    // #endregion

    // #region produs
    // GET /produs/param1/param2, al doilea opțional
    public string Produs(int param1, int? param2)
    {
        if (param2 is null)
        {
            return "Introduceți ambele valori";
        }
        // long: produsul a două numere int poate depăși tipul int
        long rezultat = (long)param1 * param2.Value;
        return rezultat.ToString();
    }
    // #endregion

    // #region operatie
    // GET /operatie/param1/param2/op, toți parametrii sunt opționali
    public string Operatie(int? param1, int? param2, string? op)
    {
        if (param1 is null) return "Introduceți parametrul 1";
        if (param2 is null) return "Introduceți parametrul 2";
        if (op is null) return "Introduceți parametrul 3";

        long a = param1.Value, b = param2.Value;
        if (op == "div" && b == 0) return "Împărțirea la 0 nu este permisă";

        long rezultat;
        switch (op)
        {
            case "plus": rezultat = a + b; break;
            case "minus": rezultat = a - b; break;
            case "ori": rezultat = a * b; break;
            case "div": rezultat = a / b; break;   // câtul împărțirii întregi
            default: return "Operație necunoscută: " + op;
        }
        return $"{a} {op} {b} = {rezultat}";
    }
    // #endregion
}
