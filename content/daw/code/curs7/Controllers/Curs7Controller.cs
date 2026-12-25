using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

// exemplele din Curs 7, peste aplicația din Laboratorul 7
public class Curs7Controller : Controller
{
    private readonly ApplicationDbContext db;

    public Curs7Controller(ApplicationDbContext context)
    {
        db = context;
    }

    // #region razor
    public async Task<IActionResult> Razor()
    {
        ViewBag.Event = new Event { Title = "Hackathon FMI 2026" };
        ViewBag.Events = await db.Events.OrderBy(e => e.Id).ToListAsync();
        ViewBag.Categories = await db.Categories.OrderBy(c => c.CategoryName).ToListAsync();
        return View();
    }
    // #endregion

    // #region indextyped
    public async Task<IActionResult> IndexTyped()
    {
        var events = await db.Events
                             .Include(e => e.Category)
                             .OrderBy(e => e.Date)
                             .ToListAsync();
        // lista se trimite către View ca Model
        return View(events);
    }
    // #endregion

    // #region titluri
    public IActionResult Titluri()
    {
        ViewBag.Title = "Titlu";
        ViewData["Title"] = "Titlu 2"; // aceeași cheie: valoarea de mai sus se pierde
        ViewData["Numar"] = 5;
        return View();
    }
    // #endregion

    // #region tempdata
    public async Task<IActionResult> Show(int id)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        return View(ev);
    }

    [HttpPost]
    public async Task<IActionResult> Delete(int id) // cererea 1
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        db.Events.Remove(ev);
        await db.SaveChangesAsync();
        TempData["message"] = "Evenimentul " + ev.Title + " a fost șters din baza de date";
        return RedirectToAction("Index");
    }

    public async Task<IActionResult> Index() // cererea 2
    {
        var events = await (from ev in db.Events
                            select ev).ToListAsync();
        ViewBag.Events = events;
        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
        }
        return View();
    }
    // #endregion

    // #region formulare
    public IActionResult NewManual()
    {
        return View();
    }

    public IActionResult NewHtml()
    {
        return View();
    }

    public IActionResult NewTag()
    {
        return View(new Event());
    }

    public async Task<IActionResult> EditHtml(int id)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        return View(ev);
    }
    // #endregion

    // #region helpere
    public async Task<IActionResult> Helpere()
    {
        ViewBag.Categorii = await db.Categories
                                    .OrderBy(c => c.CategoryName)
                                    .Select(c => new SelectListItem { Value = c.Id.ToString(), Text = c.CategoryName })
                                    .ToListAsync();
        return View(new Formular
        {
            Id = 7,
            Titlu = "Hackathon",
            Descriere = "Concurs",
            Locuri = 30,
            Pret = 9.5m,
            Data = new DateTime(2030, 11, 14, 10, 0, 0),
            EstePublic = true,
            Tip = "online",
            Parola = "secret",
            CategoryId = 1,
            CategoryIds = new List<int> { 1, 2 }
        });
    }
    // #endregion

    // #region alternative
    public async Task<IActionResult> Alternative()
    {
        Event ev = new Event { Title = "Hackathon", CategoryId = 1 };
        ev.Categ = await db.Categories
                           .OrderBy(c => c.CategoryName)
                           .Select(c => new SelectListItem { Value = c.Id.ToString(), Text = c.CategoryName })
                           .ToListAsync();
        return View(ev);
    }
    // #endregion
}
