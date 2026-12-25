using Curs8.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs8.Controllers;

// #region controller
// cererile de test nu vin dintr-un formular al aplicației, deci nu au token
[IgnoreAntiforgeryToken]
public class SurseController : Controller
{
    [HttpPost]
    public string Corp([FromBody] Articol articol) => articol.Title;

    [HttpPost]
    public string Formular([FromForm] Articol articol) => "Id = " + articol.Id + ", Title = " + articol.Title;

    [HttpPost]
    public string Implicit(Articol articol) => "Id = " + articol.Id + ", Title = " + articol.Title;

    public string Interogare([FromQuery] int id) => "id = " + id;

    public string Ruta([FromRoute] int id) => "id = " + id;

    public string Antet([FromHeader(Name = "X-Cheie")] string? cheie) => "cheie = " + cheie;

    public string Serviciu([FromServices] IWebHostEnvironment mediu) => "mediu = " + mediu.EnvironmentName;
}
// #endregion
