using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

[Authorize(Roles = "User,Organizer,Admin")]
public class AgendasController : Controller
{
    private readonly ApplicationDbContext db;
    private readonly UserManager<ApplicationUser> _userManager;

    public AgendasController(ApplicationDbContext context, UserManager<ApplicationUser> userManager)
    {
        db = context;
        _userManager = userManager;
    }

    // #region acces
    // agendele la care are acces utilizatorul curent: ale lui, iar pentru Admin, toate
    private IQueryable<Agenda> AgendeAccesibile()
    {
        var userId = _userManager.GetUserId(User);
        return User.IsInRole("Admin") ? db.Agendas : db.Agendas.Where(a => a.UserId == userId);
    }

    private IActionResult Refuz()
    {
        TempData["message"] = "Agenda nu există sau nu aveți drepturi asupra ei";
        TempData["messageType"] = "alert-danger";
        return RedirectToAction("Index");
    }
    // #endregion

    // #region citire
    [HttpGet]
    public async Task<IActionResult> Index()
    {
        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
            ViewBag.Alert = TempData["messageType"];
        }
        ViewBag.Agendas = await AgendeAccesibile().Include(a => a.User).OrderBy(a => a.Name).ToListAsync();
        return View();
    }

    [HttpGet]
    public async Task<IActionResult> Show(int id)
    {
        Agenda? agenda = await AgendeAccesibile()
                                 .Include(a => a.User)
                                 .Include(a => a.EventAgendas)
                                     .ThenInclude(ea => ea.Event)
                                         .ThenInclude(ev => ev!.Category)
                                 .FirstOrDefaultAsync(a => a.Id == id);
        return agenda is null ? Refuz() : View(agenda);
    }
    // #endregion

    // #region adaugare
    [HttpGet]
    public IActionResult New()
    {
        return View(new Agenda());
    }

    [HttpPost]
    public async Task<IActionResult> New(Agenda agenda)
    {
        agenda.UserId = _userManager.GetUserId(User);
        if (!ModelState.IsValid)
        {
            return View(agenda);
        }
        db.Agendas.Add(agenda);
        await db.SaveChangesAsync();
        TempData["message"] = "Agenda a fost adăugată";
        TempData["messageType"] = "alert-success";
        return RedirectToAction("Index");
    }
    // #endregion

    // #region editare
    [HttpGet]
    public async Task<IActionResult> Edit(int id)
    {
        Agenda? agenda = await AgendeAccesibile().FirstOrDefaultAsync(a => a.Id == id);
        return agenda is null ? Refuz() : View(agenda);
    }

    [HttpPost]
    public async Task<IActionResult> Edit(int id, Agenda requestAgenda)
    {
        Agenda? agenda = await AgendeAccesibile().FirstOrDefaultAsync(a => a.Id == id);
        if (agenda is null)
        {
            return Refuz();
        }
        if (!ModelState.IsValid)
        {
            return View(requestAgenda);
        }
        agenda.Name = requestAgenda.Name;
        await db.SaveChangesAsync();
        TempData["message"] = "Agenda a fost modificată";
        TempData["messageType"] = "alert-success";
        return RedirectToAction("Index");
    }

    [HttpPost]
    public async Task<IActionResult> Delete(int id)
    {
        Agenda? agenda = await AgendeAccesibile().FirstOrDefaultAsync(a => a.Id == id);
        if (agenda is null)
        {
            return Refuz();
        }
        db.Agendas.Remove(agenda); // legăturile din EventAgendas se șterg în cascadă
        await db.SaveChangesAsync();
        TempData["message"] = "Agenda a fost ștearsă";
        TempData["messageType"] = "alert-success";
        return RedirectToAction("Index");
    }
    // #endregion
}
