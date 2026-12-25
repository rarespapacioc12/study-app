using System.Net.Mime;
using Microsoft.AspNetCore.Mvc;

namespace Curs4.Controllers;

public class RaspunsuriController : Controller
{
    // #region text
    public string Text()
    {
        return "Răspuns de tip string";
    }

    // Răspuns folosind Content()
    public IActionResult ContentExample()
    {
        return Content("Răspuns folosind Content()");
    }
    // #endregion

    // #region tipuri
    public IActionResult JsonExample() => Json(new { Id = 1, Name = "Ana" });
    public IActionResult Gol() => new EmptyResult();
    public IActionResult Fragment() => PartialView("_Fragment");
    // #endregion

    // #region download
    public IActionResult Download()
    {
        // calea completă către fișier, valabilă pe orice calculator
        string filePath = Path.Combine(Directory.GetCurrentDirectory(), "Files", "myfile.txt");

        // Verificăm dacă fișierul există pe server
        if (!System.IO.File.Exists(filePath))
        {
            return NotFound("Fișierul nu a fost găsit pe server");
        }

        // Se citește fișierul ca secvență de bytes
        byte[] fileBytes = System.IO.File.ReadAllBytes(filePath);

        // Numele sub care fișierul va fi descărcat
        string downloadName = Path.GetFileName(filePath);

        // Tipul de conținut: application/octet-stream
        string contentType = MediaTypeNames.Application.Octet;

        return File(fileBytes, contentType, downloadName);
    }
    // #endregion

    // #region redirect
    public IActionResult LaUrl() => Redirect("/Home/Index");
    public IActionResult LaRuta() => RedirectToRoute("students_show", new { id = 5 });
    public IActionResult LaValori() => RedirectToRoute(new { controller = "Home", action = "Privacy" });
    public IActionResult LaActiune() => RedirectToAction("Text");
    public IActionResult LaAltController() => RedirectToAction("Edit", "Students", new { id = 5 });
    public IActionResult Permanent() => RedirectPermanent("/Home/Index");
    // #endregion

    // #region status
    public StatusCodeResult BadRequestExample()
    {
        return StatusCode(StatusCodes.Status400BadRequest);
    }

    public StatusCodeResult UnauthorizedExample()
    {
        return StatusCode(StatusCodes.Status401Unauthorized);
    }

    public IActionResult ForbiddenExample()
    {
        return StatusCode(StatusCodes.Status403Forbidden);
    }

    public IActionResult NotFoundExample()
    {
        return NotFound();   // la fel ca StatusCode(StatusCodes.Status404NotFound)
    }
    // #endregion

    // #region selectori
    [ActionName("afisare")]
    public IActionResult Lista()
    {
        return Content("raspunsuri/afisare");
    }

    [NonAction]
    public string Ajutor()
    {
        return "publică, dar fără URL";
    }

    [AcceptVerbs("GET", "POST")]
    public string Verb()
    {
        return "Verbul cererii: " + Request.Method;
    }
    // #endregion

    // View-ul Error din Views/Shared cere un model ErrorViewModel
    public IActionResult Eroare() => View("Error");
}
