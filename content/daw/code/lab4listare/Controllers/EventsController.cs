using Laborator4.Models;
using Microsoft.AspNetCore.Mvc;

namespace Laborator4.Controllers;

public class EventsController : Controller
{
    // #region nonaction
    // Metodă publică, dar nu acțiune: nu are URL.
    [NonAction]
    public Event[] GetEvents()
    {
        // Id-ul fiecărui eveniment este egal cu poziția lui în array
        Event[] events =
        [
            new Event { Id = 0, Title = "Hackathon FMI 2026",
                Description = "Concurs de programare de 24 de ore, în echipe de câte 3 studenți.",
                Date = new DateTime(2026, 11, 14, 10, 0, 0), Location = "Facultatea de Matematică și Informatică" },
            new Event { Id = 1, Title = "Conferința Tech Week București",
                Description = "Prezentări despre cloud, inteligență artificială și securitate.",
                Date = new DateTime(2026, 10, 21, 9, 0, 0), Location = "Romexpo" },
            new Event { Id = 2, Title = "Workshop ASP.NET Core MVC",
                Description = "Se construiește pas cu pas o aplicație web cu Controller-e și View-uri.",
                Date = new DateTime(2026, 10, 28, 16, 0, 0), Location = "Laboratorul 308, FMI" },
            new Event { Id = 3, Title = "Concert de toamnă",
                Description = "Concert în aer liber cu trupe studențești.",
                Date = new DateTime(2026, 10, 31, 19, 0, 0), Location = "Arenele Romane" },
            new Event { Id = 4, Title = "Crosul studenților",
                Description = "Alergare de 5 km, deschisă tuturor studenților.",
                Date = new DateTime(2026, 10, 17, 10, 0, 0), Location = "Parcul Tineretului" }
        ];
        return events;
    }
    // #endregion

    // #region index
    [HttpGet]
    [ActionName("listare")]
    public IActionResult Index()
    {
        Event[] events = GetEvents();
        // array-ul de evenimente ajunge în View
        ViewBag.Events = events;
        // View() ar căuta listare.cshtml, după numele acțiunii
        return View("Index");
    }
    // #endregion

    // #region show
    // Afișarea unui singur eveniment
    [HttpGet]
    public IActionResult Show(int? id)
    {
        Event[] events = GetEvents();

        if (id is null)
        {
            ViewBag.ErrorMessage = "Nu a fost specificat id-ul evenimentului.";
            return View("Error");
        }

        // Se caută evenimentul cu id-ul primit (verificare explicită, fără excepții)
        Event? ev = null;
        foreach (Event item in events)
        {
            if (item.Id == id)
            {
                ev = item;
            }
        }

        if (ev is null)
        {
            // codul 404 (Not Found) împreună cu View-ul de eroare
            Response.StatusCode = StatusCodes.Status404NotFound;
            ViewBag.ErrorMessage = "Evenimentul căutat nu poate fi găsit! Id căutat: " + id + ".";
            return View("Error");
        }

        ViewBag.Event = ev;
        return View();
    }
    // #endregion

    // #region newget
    // GET: afișarea formularului de creare
    [HttpGet]
    public IActionResult New()
    {
        return View();
    }
    // #endregion

    // #region newpost
    // POST: datele din formular ajung în proprietățile lui ev
    [HttpPost]
    public IActionResult New(Event ev)
    {
        // aici ar fi codul care adaugă evenimentul în baza de date
        ViewBag.EventTitle = ev.Title;
        return View("NewPostMethod");
    }
    // #endregion

    // #region editget
    // GET: formularul completat cu datele evenimentului
    [HttpGet]
    public IActionResult Edit(int? id)
    {
        Event? ev = GetEvents().FirstOrDefault(e => e.Id == id);
        if (ev is null)
        {
            Response.StatusCode = StatusCodes.Status404NotFound;
            ViewBag.ErrorMessage = "Evenimentul căutat nu poate fi găsit! Id căutat: " + id + ".";
            return View("Error");
        }
        ViewBag.Event = ev;
        return View();
    }
    // #endregion

    // #region editpost
    // POST: datele modificate
    [HttpPost]
    public IActionResult Edit(Event ev)
    {
        // aici ar fi codul care modifică evenimentul în baza de date
        ViewBag.EventId = ev.Id;
        ViewBag.EventTitle = ev.Title;
        return View("EditMethod");
    }
    // #endregion

    // #region delete
    [HttpPost]
    public IActionResult Delete(int id)
    {
        // aici ar fi codul care șterge evenimentul din baza de date
        return RedirectToAction("listare");
    }
    // #endregion
}
