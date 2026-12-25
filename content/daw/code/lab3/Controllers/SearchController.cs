using Microsoft.AspNetCore.Mvc;

namespace Laborator3.Controllers;

// #region search
public class SearchController : Controller
{
    // /search/telefon/0722123456 -> Căutare pentru nr de telefon: 0722123456
    public string NumarTelefon(string? telef)
    {
        if (telef == null)
        {
            return "Introduceți numărul de telefon";
        }

        if (telef.Length < 10)
            return "Numărul de telefon nu are suficiente cifre";
        else if (telef.Length > 10)
            return "Numărul de telefon are prea multe cifre";
        else
            return "Căutare pentru nr de telefon: " + telef;
    }
}
// #endregion
