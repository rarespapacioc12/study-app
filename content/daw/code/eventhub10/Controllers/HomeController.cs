using System.Diagnostics;
using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

public class HomeController : Controller
{
    private readonly ApplicationDbContext db;

    public HomeController(ApplicationDbContext context)
    {
        db = context;
    }

    // #region index
    public async Task<IActionResult> Index()
    {
        if (User.Identity?.IsAuthenticated == true)
        {
            return RedirectToAction("Index", "Events");
        }

        // evenimentele care urmează (de astăzi încolo), în ordinea datei
        var events = db.Events
                       .Where(ev => ev.Date >= DateTime.Today)
                       .OrderBy(ev => ev.Date)
                       .ThenBy(ev => ev.Id);

        // primul eveniment sau null, dacă nu există niciunul
        ViewBag.FirstEvent = await events.FirstOrDefaultAsync();

        // următoarele două
        ViewBag.Events = await events.Skip(1).Take(2).ToListAsync();
        return View();
    }
    // #endregion

    public IActionResult Privacy()
    {
        return View();
    }

    [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
    public IActionResult Error()
    {
        return View(new ErrorViewModel { RequestId = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
    }
}
