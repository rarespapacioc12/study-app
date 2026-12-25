using Microsoft.AspNetCore.Mvc;

namespace Curs8.Controllers;

// #region controller
public class AtacController : Controller
{
    [HttpGet]
    public IActionResult Index() => View();

    // acoperită de filtrul global din Program.cs
    [HttpPost]
    public IActionResult Delete(int id) => Content("Evenimentul " + id + " a fost șters");

    // cum s-ar comporta aplicația fără filtru
    [IgnoreAntiforgeryToken]
    [HttpPost]
    public IActionResult DeleteFaraProtectie(int id) => Content("Evenimentul " + id + " a fost șters");
}
// #endregion
