using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

public class EventsController : Controller
{
    // #region constructor
    private readonly ApplicationDbContext db;

    // contextul este primit prin Dependency Injection
    public EventsController(ApplicationDbContext context)
    {
        db = context;
    }
    // #endregion

    // #region index
    [HttpGet]
    public IActionResult Index()
    {
        // Include aduce și categoria fiecărui eveniment (INNER JOIN)
        var events = db.Events.Include(e => e.Category).OrderBy(e => e.Date);
        ViewBag.Events = events;
        return View();
    }
    // #endregion

    // #region show
    [HttpGet]
    public IActionResult Show(int id)
    {
        Event? ev = db.Events
                      .Include(e => e.Category)
                      .Include(e => e.Reviews)
                      .FirstOrDefault(e => e.Id == id);
        if (ev is null)
        {
            return NotFound();
        }
        ViewBag.Event = ev;
        return View();
    }
    // #endregion

    // #region new
    [HttpGet]
    public IActionResult New()
    {
        // lista din care se alege categoria (dropdown)
        ViewBag.Categories = db.Categories.OrderBy(c => c.CategoryName).ToList();
        return View();
    }

    [HttpPost]
    public IActionResult New(Event ev)
    {
        try
        {
            db.Events.Add(ev);
            db.SaveChanges();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return RedirectToAction("New");
        }
    }
    // #endregion

    // #region edit
    [HttpGet]
    public IActionResult Edit(int id)
    {
        Event? ev = db.Events.Find(id);
        if (ev is null)
        {
            return NotFound();
        }
        ViewBag.Event = ev;
        ViewBag.Categories = db.Categories.OrderBy(c => c.CategoryName).ToList();
        return View();
    }

    [HttpPost]
    public IActionResult Edit(int id, Event requestEvent)
    {
        Event? ev = db.Events.Find(id);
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
            db.SaveChanges();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return RedirectToAction("Edit", new { id });
        }
    }
    // #endregion

    // #region delete
    [HttpPost]
    public IActionResult Delete(int id)
    {
        Event? ev = db.Events.Find(id);
        if (ev is null)
        {
            return NotFound();
        }
        db.Events.Remove(ev); // recenziile se șterg în cascadă
        db.SaveChanges();
        return RedirectToAction("Index");
    }
    // #endregion
}
