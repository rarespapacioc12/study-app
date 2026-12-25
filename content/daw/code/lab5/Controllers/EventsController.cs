using Laborator5.Models;
using Microsoft.AspNetCore.Mvc;

namespace Laborator5.Controllers;

public class EventsController : Controller
{
    // #region constructor
    private readonly AppDbContext _db;

    // contextul este primit prin Dependency Injection
    public EventsController(AppDbContext context)
    {
        _db = context;
    }
    // #endregion

    // #region index
    // GET /Events/Index
    public IActionResult Index()
    {
        var events = from ev in _db.Events
                     orderby ev.Date
                     select ev;

        ViewBag.Events = events;

        return View();
    }
    // #endregion

    // #region show
    // GET /Events/Show/1
    public IActionResult Show(int id)
    {
        Event? ev = _db.Events.Find(id);

        if (ev == null)
        {
            return NotFound();
        }

        ViewBag.Event = ev;

        return View();
    }
    // #endregion

    // #region new
    // GET /Events/New: formularul gol
    public IActionResult New()
    {
        return View();
    }

    // POST /Events/New: datele din formular, legate prin model binding
    [HttpPost]
    public IActionResult New(Event ev)
    {
        try
        {
            _db.Events.Add(ev);
            _db.SaveChanges();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return View();
        }
    }
    // #endregion

    // #region edit
    // GET /Events/Edit/1: formularul completat cu valorile din baza de date
    public IActionResult Edit(int id)
    {
        Event? ev = _db.Events.Find(id);

        if (ev == null)
        {
            return NotFound();
        }

        ViewBag.Event = ev;

        return View();
    }

    // POST /Events/Edit/1: id vine din rută, requestEvent din formular
    [HttpPost]
    public IActionResult Edit(int id, Event requestEvent)
    {
        Event? ev = _db.Events.Find(id);

        if (ev == null)
        {
            return NotFound();
        }

        try
        {
            ev.Title = requestEvent.Title;
            ev.Description = requestEvent.Description;
            ev.Date = requestEvent.Date;
            ev.Location = requestEvent.Location;
            _db.SaveChanges();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return RedirectToAction("Edit", new { id });
        }
    }
    // #endregion

    // #region delete
    // POST /Events/Delete/1
    [HttpPost]
    public IActionResult Delete(int id)
    {
        Event? ev = _db.Events.Find(id);

        if (ev == null)
        {
            return NotFound();
        }

        _db.Events.Remove(ev);
        _db.SaveChanges();

        return RedirectToAction("Index");
    }
    // #endregion
}
