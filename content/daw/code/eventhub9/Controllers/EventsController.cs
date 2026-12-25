using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

// #region autorizare
[Authorize] // doar utilizatorii autentificați au acces la acțiunile acestui Controller
public class EventsController : Controller
// #endregion
{
    // #region constructor
    // PASUL 10: contextul și managerii se primesc prin Dependency Injection
    private readonly ApplicationDbContext db;
    private readonly UserManager<ApplicationUser> _userManager;
    private readonly RoleManager<IdentityRole> _roleManager;
    private readonly IWebHostEnvironment _env;

    public EventsController(
        ApplicationDbContext context,
        UserManager<ApplicationUser> userManager,
        RoleManager<IdentityRole> roleManager,
        IWebHostEnvironment env)
    {
        db = context;
        _userManager = userManager;
        _roleManager = roleManager;
        _env = env;
    }
    // #endregion

    // #region index
    [HttpGet]
    [Authorize(Roles = "User,Organizer,Admin")]
    public async Task<IActionResult> Index()
    {
        // interogarea se construiește aici, dar nu se execută încă
        var query = db.Events
                      .Include(e => e.Category)
                      .Include(e => e.User) // organizatorul
                      .OrderBy(e => e.Date);
        // interogarea se execută aici
        ViewBag.Events = await query.ToListAsync();

        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
            ViewBag.Alert = TempData["messageType"];
        }
        return View();
    }
    // #endregion

    // #region show
    [HttpGet]
    [Authorize(Roles = "User,Organizer,Admin")]
    public async Task<IActionResult> Show(int id)
    {
        Event? ev = await db.Events
                            .Include(e => e.Category) // categoria
                            .Include(e => e.User)     // organizatorul
                            .Include(e => e.Reviews)  // recenziile
                                .ThenInclude(r => r.User) // autorii recenziilor
                            .Where(e => e.Id == id)   // evenimentul cu id-ul primit
                            .FirstOrDefaultAsync();
        if (ev is null)
        {
            return NotFound();
        }
        SetAccessRights();
        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
            ViewBag.Alert = TempData["messageType"];
        }
        return View(ev);
    }
    // #endregion

    // #region showpost
    // adăugarea unei recenzii, din formularul aflat în pagina evenimentului
    [HttpPost]
    [Authorize(Roles = "User,Organizer,Admin")]
    public async Task<IActionResult> Show([FromForm] Review rev)
    {
        rev.Date = DateTime.Now;
        // autorul se preia din contul autentificat, niciodată din formular
        rev.UserId = _userManager.GetUserId(User);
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
                                .Include(e => e.User)
                                .Include(e => e.Reviews)
                                    .ThenInclude(r => r.User)
                                .Where(e => e.Id == rev.EventId)
                                .FirstOrDefaultAsync();
            if (ev is null)
            {
                return NotFound();
            }
            SetAccessRights();
            return View(ev);
        }
    }
    // #endregion

    // #region newget
    [HttpGet]
    [Authorize(Roles = "Organizer,Admin")]
    public async Task<IActionResult> New()
    {
        Event ev = new Event();
        ev.Categ = await GetAllCategories();
        return View(ev);
    }
    // #endregion

    // #region newpost
    [HttpPost]
    [Authorize(Roles = "Organizer,Admin")]
    public async Task<IActionResult> New(Event ev, IFormFile? Image)
    {
        // organizatorul este contul curent; o valoare trimisă în cerere este suprascrisă
        ev.UserId = _userManager.GetUserId(User);

        if (Image != null && Image.Length > 0)
        {
            // a venit un fișier: eroarea „Imaginea este obligatorie”, pusă la binding, se elimină
            ModelState.Remove(nameof(ev.Image));
            // extensia, dintr-o listă permisă
            var allowedExtensions = new[] { ".jpg", ".jpeg", ".png", ".gif", ".mp4", ".mov" };
            var fileExtension = Path.GetExtension(Image.FileName).ToLowerInvariant();
            if (!allowedExtensions.Contains(fileExtension))
            {
                ModelState.AddModelError("Image", "Fișierul trebuie să fie o imagine (jpg, jpeg, png, gif) sau un video (mp4, mov).");
                ev.Categ = await GetAllCategories();
                return View(ev);
            }
            // dimensiunea: cel mult 10 MB
            if (Image.Length > 10 * 1024 * 1024)
            {
                ModelState.AddModelError("Image", "Fișierul nu poate depăși 10 MB.");
                ev.Categ = await GetAllCategories();
                return View(ev);
            }
            // numele este generat de aplicație, nu preluat de la browser
            var fileName = Guid.NewGuid().ToString() + fileExtension;
            var folder = Path.Combine(_env.WebRootPath, "images");
            Directory.CreateDirectory(folder);
            using (var fileStream = new FileStream(Path.Combine(folder, fileName), FileMode.Create))
            {
                await Image.CopyToAsync(fileStream);
            }
            // în bază ajunge doar calea
            ev.Image = "/images/" + fileName;
        }

        if (TryValidateModel(ev))
        {
            db.Events.Add(ev);
            await db.SaveChangesAsync();
            TempData["message"] = "Evenimentul a fost adăugat";
            TempData["messageType"] = "alert-success";
            return RedirectToAction("Index");
        }
        ev.Categ = await GetAllCategories();
        return View(ev);
    }
    // #endregion

    // #region editget
    [HttpGet]
    [Authorize(Roles = "Organizer,Admin")]
    public async Task<IActionResult> Edit(int id)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        if (ev.UserId == _userManager.GetUserId(User) || User.IsInRole("Admin"))
        {
            ev.Categ = await GetAllCategories();
            return View(ev);
        }
        TempData["message"] = "Nu aveți dreptul să faceți modificări asupra unui eveniment care nu vă aparține";
        TempData["messageType"] = "alert-danger";
        return RedirectToAction("Index");
    }
    // #endregion

    // #region editpost
    [HttpPost]
    [Authorize(Roles = "Organizer,Admin")]
    public async Task<IActionResult> Edit(int id, Event requestEvent)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        // aceeași verificare ca la GET: cererea POST poate fi trimisă și fără formular
        if (ev.UserId != _userManager.GetUserId(User) && !User.IsInRole("Admin"))
        {
            TempData["message"] = "Nu aveți dreptul să faceți modificări asupra unui eveniment care nu vă aparține";
            TempData["messageType"] = "alert-danger";
            return RedirectToAction("Index");
        }
        // imaginea nu se schimbă la editare, deci nu face parte din formular
        ModelState.Remove(nameof(Event.Image));
        if (ModelState.IsValid)
        {
            ev.Title = requestEvent.Title;
            ev.Description = requestEvent.Description;
            ev.Date = requestEvent.Date;
            ev.Location = requestEvent.Location;
            ev.CategoryId = requestEvent.CategoryId;
            await db.SaveChangesAsync();
            TempData["message"] = "Evenimentul a fost modificat";
            TempData["messageType"] = "alert-success";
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
    [Authorize(Roles = "Organizer,Admin")]
    public async Task<IActionResult> Delete(int id)
    {
        Event? ev = await db.Events.FindAsync(id);
        if (ev is null)
        {
            return NotFound();
        }
        if (ev.UserId != _userManager.GetUserId(User) && !User.IsInRole("Admin"))
        {
            TempData["message"] = "Nu aveți dreptul să ștergeți un eveniment care nu vă aparține";
            TempData["messageType"] = "alert-danger";
            return RedirectToAction("Index");
        }
        db.Events.Remove(ev);
        await db.SaveChangesAsync();
        TempData["message"] = "Evenimentul a fost șters";
        TempData["messageType"] = "alert-success";
        return RedirectToAction("Index");
    }
    // #endregion

    // pagină cu alt Layout
    [HttpGet]
    public IActionResult IndexNou()
    {
        return View();
    }

    // #region drepturi
    // datele după care View-ul Show decide ce butoane afișează
    private void SetAccessRights()
    {
        ViewBag.AfisareButoane = User.IsInRole("Organizer") || User.IsInRole("Admin");
        ViewBag.UserCurent = _userManager.GetUserId(User);
        ViewBag.EsteAdmin = User.IsInRole("Admin");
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
