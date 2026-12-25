using EventHub.Data;
using EventHub.Models;
using EventHub.Services;
using Ganss.Xss;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

[Authorize] // doar utilizatorii autentificați au acces la acțiunile acestui Controller
public class EventsController : Controller
{
    // #region constructor
    // PASUL 10: contextul și managerii se primesc prin Dependency Injection
    private readonly ApplicationDbContext db;
    private readonly UserManager<ApplicationUser> _userManager;
    private readonly RoleManager<IdentityRole> _roleManager;
    private readonly IWebHostEnvironment _env;
    private readonly ISentimentAnalysisService _sentimentService;

    public EventsController(
        ApplicationDbContext context,
        UserManager<ApplicationUser> userManager,
        RoleManager<IdentityRole> roleManager,
        IWebHostEnvironment env,
        ISentimentAnalysisService sentimentService)
    {
        db = context;
        _userManager = userManager;
        _roleManager = roleManager;
        _env = env;
        _sentimentService = sentimentService;
    }
    // #endregion

    // #region index
    [HttpGet]
    [Authorize(Roles = "User,Organizer,Admin")]
    public async Task<IActionResult> Index()
    {
        IQueryable<Event> events = db.Events
                                     .Include(e => e.Category)
                                     .Include(e => e.User)
                                     .OrderBy(e => e.Date)
                                     .ThenBy(e => e.Id);

        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
            ViewBag.Alert = TempData["messageType"];
        }

        // MOTORUL DE CĂUTARE: /Events/Index?search=valoare
        var search = HttpContext.Request.Query["search"].ToString().Trim();
        if (search != "")
        {
            // în eveniment (titlu și descriere)
            List<int> eventIds = await db.Events
                .Where(ev => ev.Title.Contains(search) || ev.Description.Contains(search))
                .Select(ev => ev.Id)
                .ToListAsync();

            // în conținutul recenziilor
            List<int> eventIdsOfReviewsWithSearchString = await db.Reviews
                .Where(r => r.Content.Contains(search))
                .Select(r => r.EventId)
                .ToListAsync();

            // id-urile găsite, fără dubluri
            List<int> mergedIds = eventIds.Union(eventIdsOfReviewsWithSearchString).ToList();

            events = db.Events.Where(ev => mergedIds.Contains(ev.Id))
                              .Include(e => e.Category)
                              .Include(e => e.User)
                              .OrderBy(e => e.Date)
                              .ThenBy(e => e.Id);
        }
        ViewBag.SearchString = search;

        // AFIȘAREA PAGINATĂ: 3 evenimente pe pagină
        int _perPage = 3;
        int totalItems = await events.CountAsync();
        int lastPage = (int)Math.Ceiling((double)totalItems / _perPage);

        if (!int.TryParse(HttpContext.Request.Query["page"], out int currentPage) || currentPage < 1)
        {
            currentPage = 1;
        }
        if (lastPage > 0 && currentPage > lastPage)
        {
            currentPage = lastPage;
        }

        // câte evenimente s-au afișat pe paginile anterioare
        var offset = (currentPage - 1) * _perPage;
        var paginatedEvents = await events.Skip(offset).Take(_perPage).ToListAsync();

        ViewBag.lastPage = lastPage;
        ViewBag.CurrentPage = currentPage;
        ViewBag.Events = paginatedEvents;
        ViewBag.PaginationBaseUrl = search != ""
            ? "/Events/Index/?search=" + Uri.EscapeDataString(search) + "&page"
            : "/Events/Index/?page";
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
        await SetUserAgendas();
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
            // apelul trece prin rețea; cu await, firul de execuție nu este blocat
            var sentimentResult = await _sentimentService.AnalyzeSentimentAsync(rev.Content);
            // dacă analiza nu reușește, recenzia se salvează fără etichetă
            if (sentimentResult.Success)
            {
                rev.SentimentLabel = sentimentResult.Label;
                rev.SentimentConfidence = sentimentResult.Confidence;
                rev.SentimentAnalyzedAt = DateTime.Now;
            }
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
            await SetUserAgendas();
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

        // se păstrează doar elementele HTML sigure din descrierea scrisă în editor
        ev.Description = new HtmlSanitizer().Sanitize(ev.Description ?? "");
        if (string.IsNullOrWhiteSpace(ev.Description))
        {
            ModelState.AddModelError(nameof(Event.Description), "Descrierea evenimentului este obligatorie");
        }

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
        // descrierea se sanitizează și la editare
        requestEvent.Description = new HtmlSanitizer().Sanitize(requestEvent.Description ?? "");
        if (string.IsNullOrWhiteSpace(requestEvent.Description))
        {
            ModelState.AddModelError(nameof(Event.Description), "Descrierea evenimentului este obligatorie");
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

    // #region agenda
    // adăugarea evenimentului într-o agendă, din pagina evenimentului
    [HttpPost]
    [Authorize(Roles = "User,Organizer,Admin")]
    public async Task<IActionResult> AddAgenda([FromForm] int eventId, [FromForm] int agendaId)
    {
        var userId = _userManager.GetUserId(User);
        // agenda trebuie să existe și să aparțină utilizatorului, iar evenimentul să existe
        bool permis = await db.Agendas.AnyAsync(a => a.Id == agendaId && a.UserId == userId)
                      && await db.Events.AnyAsync(e => e.Id == eventId);
        if (!permis)
        {
            TempData["message"] = "Evenimentul nu a putut fi adăugat în agendă";
            TempData["messageType"] = "alert-danger";
        }
        else if (await db.EventAgendas.AnyAsync(ea => ea.EventId == eventId && ea.AgendaId == agendaId))
        {
            TempData["message"] = "Evenimentul este deja în agendă";
            TempData["messageType"] = "alert-danger";
        }
        else
        {
            db.EventAgendas.Add(new EventAgenda { EventId = eventId, AgendaId = agendaId, AddedDate = DateTime.Now });
            await db.SaveChangesAsync();
            TempData["message"] = "Evenimentul a fost adăugat în agendă";
            TempData["messageType"] = "alert-success";
        }
        return Redirect("/Events/Show/" + eventId);
    }

    // agendele utilizatorului curent, pentru dropdown
    private async Task SetUserAgendas()
    {
        var userId = _userManager.GetUserId(User);
        ViewBag.UserAgendas = await db.Agendas
                                      .Where(a => a.UserId == userId)
                                      .OrderBy(a => a.Name)
                                      .ToListAsync();
    }
    // #endregion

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
