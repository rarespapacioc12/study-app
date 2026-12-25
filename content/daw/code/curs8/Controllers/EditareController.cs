using Curs8.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs8.Controllers;

// #region controller
public class EditareController : Controller
{
    [HttpGet]
    public IActionResult Edit(int id) => View(new Articol { Id = id, Title = "Titlu vechi" });

    [HttpPost]
    public IActionResult Edit(int id, Articol articol) =>
        Content("adresa " + Request.Path + ", id = " + id + ", articol.Id = " + articol.Id);
}
// #endregion
