using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

public class EventsController : Controller
{
    private readonly ApplicationDbContext db;

    public EventsController(ApplicationDbContext context)
    {
        db = context;
    }

    // #region index
    [HttpGet]
    public async Task<IActionResult> Index()
    {
        // interogarea se construiește aici, dar nu se execută încă
        var query = db.Events
                      .Include(e => e.Category)
                      .OrderBy(e => e.Date);
        // interogarea se execută aici
        ViewBag.Events = await query.ToListAsync();

        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
        }
        return View();
    }
    // #endregion

    // #region show
    [HttpGet]
    public async Task<IActionResult> Show(int id)
    {
        Event? ev = await db.Events
                            .Include(e => e.Category) // categoria
                            .Include(e => e.Reviews)  // recenziile
                            .Where(e => e.Id == id)   // evenimentul cu id-ul primit
                            .FirstOrDefaultAsync();
        if (ev is null)
        {
            return NotFound();
        }
        return View(ev);
    }
    // #endregion

    // #region newget
    [HttpGet]
    public async Task<IActionResult> New()
    {
        Event ev = new Event();
        ev.Categ = await GetAllCategories();
        return View(ev);
    }
    // #endregion

    // #region newpost
    [HttpPost]
    public async Task<IActionResult> New(Event ev)
    {
        try
        {
            db.Events.Add(ev);
            await db.SaveChangesAsync();
            TempData["message"] = "Evenimentul a fost adăugat";
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            // formularul nu trimite lista categoriilor, deci se completează din nou
            ev.Categ = await GetAllCategories();
            return View(ev);
        }
    }
    // #endregion

    // #region editget
    [HttpGet]
    public async Task<IActionResult> Edit(int id)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        ev.Categ = await GetAllCategories();
        return View(ev);
    }
    // #endregion

    // #region editpost
    [HttpPost]
    public async Task<IActionResult> Edit(int id, Event requestEvent)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        try
        {
            ev.Title = requestEvent.Title;
            ev.Description = requestEvent.Description;
            ev.Date = requestEvent.Date;
            ev.Location = requestEvent.Location;
            ev.CategoryId = requestEvent.CategoryId;
            await db.SaveChangesAsync();
            TempData["message"] = "Evenimentul a fost modificat";
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            requestEvent.Categ = await GetAllCategories();
            return View(requestEvent);
        }
    }
    // #endregion

    // #region delete
    [HttpPost]
    public async Task<IActionResult> Delete(int id)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        db.Events.Remove(ev);
        await db.SaveChangesAsync();
        TempData["message"] = "Evenimentul a fost șters";
        return RedirectToAction("Index");
    }
    // #endregion

    // #region categorii
    [NonAction]
    public async Task<IEnumerable<SelectListItem>> GetAllCategories()
    {
        var selectList = new List<SelectListItem>();
        var categories = await (from cat in db.Categories
                                orderby cat.CategoryName
                                select cat).ToListAsync();
        foreach (var category in categories)
        {
            selectList.Add(new SelectListItem
            {
                Value = category.Id.ToString(), // valoarea trimisă de formular
                Text = category.CategoryName    // textul afișat
            });
        }
        return selectList;
    }
    // #endregion
}
