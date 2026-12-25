using Curs8.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs8.Controllers;

// #region controller
public class SumarController : Controller
{
    [HttpGet]
    public IActionResult Index() => View(new Articol());

    [HttpPost]
    public IActionResult Index(Articol model)
    {
        if (string.IsNullOrEmpty(model.Title))
        {
            // cheia goală: eroare generală a modelului, nu a unui câmp
            ModelState.AddModelError(string.Empty, "Titlul trebuie completat");
        }
        return View(model);
    }
}
// #endregion
