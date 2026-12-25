using EventHub.Data;
using EventHub.Models;
using EventHub.ViewModels;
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

    // #region showpost
    // adăugarea unei recenzii, din formularul aflat în pagina evenimentului
    [HttpPost]
    public async Task<IActionResult> Show([FromForm] Review rev)
    {
        rev.Date = DateTime.Now;
        if (ModelState.IsValid)
        {
            db.Reviews.Add(rev);
            await db.SaveChangesAsync();
            return Redirect("/Events/Show/" + rev.EventId);
        }
        else
        {
            // pagina se afișează din nou, cu evenimentul întreg și mesajul de validare
            Event? ev = await db.Events
                                .Include(e => e.Category)
                                .Include(e => e.Reviews)
                                .Where(e => e.Id == rev.EventId)
                                .FirstOrDefaultAsync();
            if (ev is null)
            {
                return NotFound();
            }
            return View(ev);
        }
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
        if (ModelState.IsValid)
        {
            db.Events.Add(ev);
            await db.SaveChangesAsync();
            TempData["message"] = "Evenimentul a fost adăugat";
            return RedirectToAction("Index");
        }
        else
        {
            // formularul se afișează din nou, cu datele, mesajele și lista categoriilor
            ev.Categ = await GetAllCategories();
            return View(ev);
        }
    }
    // #endregion

    // #region viewmodel
    [HttpGet]
    public async Task<IActionResult> NewWithViewModel()
    {
        var model = new EventFormViewModel { Categories = await GetAllCategories() };
        return View(model);
    }

    [HttpPost]
    public async Task<IActionResult> NewWithViewModel(EventFormViewModel model)
    {
        if (!ModelState.IsValid)
        {
            model.Categories = await GetAllCategories();
            return View(model);
        }
        // entitatea se construiește pe server, doar din câmpurile permise
        var ev = new Event
        {
            Title = model.Title,
            Description = model.Description,
            Date = model.Date,
            Location = model.Location,
            CategoryId = model.CategoryId
        };
        db.Events.Add(ev);
        await db.SaveChangesAsync();
        TempData["message"] = "Evenimentul a fost adăugat";
        return RedirectToAction("Index");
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
        if (ModelState.IsValid)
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
        else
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

    // #region indexnou
    // pagină cu alt Layout
    [HttpGet]
    public IActionResult IndexNou()
    {
        return View();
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
