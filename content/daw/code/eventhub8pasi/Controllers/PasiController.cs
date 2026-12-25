using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

// Stările intermediare din Laboratorul 8. Pasul 1 este chiar /Events/New, moștenit din Laboratorul 7.
public class PasiController : Controller
{
    private readonly ApplicationDbContext db;

    public PasiController(ApplicationDbContext context)
    {
        db = context;
    }

    [HttpGet]
    public async Task<IActionResult> Mesaje() => View("New", new Event { Categ = await Categorii() });

    [HttpGet]
    public async Task<IActionResult> Verificare() => View("New", new Event { Categ = await Categorii() });

    // #region mesaje
    // exercițiul 2: View-ul afișează mesajele, dar acțiunea nu verifică ModelState
    [HttpPost]
    public async Task<IActionResult> Mesaje(Event ev)
    {
        try
        {
            db.Events.Add(ev);
            await db.SaveChangesAsync();
            return RedirectToAction("Index", "Events");
        }
        catch (Exception)
        {
            ev.Categ = await Categorii();
            return View("New", ev);
        }
    }
    // #endregion

    // #region verificare
    // exercițiul 3: ModelState este verificat, dar Category nu este încă opțională
    [HttpPost]
    public async Task<IActionResult> Verificare(Event ev)
    {
        if (ModelState.IsValid)
        {
            db.Events.Add(ev);
            await db.SaveChangesAsync();
            return RedirectToAction("Index", "Events");
        }
        else
        {
            ev.Categ = await Categorii();
            return View("New", ev);
        }
    }
    // #endregion

    private async Task<IEnumerable<SelectListItem>> Categorii() =>
        await db.Categories.OrderBy(c => c.CategoryName)
                .Select(c => new SelectListItem { Value = c.Id.ToString(), Text = c.CategoryName })
                .ToListAsync();
}
