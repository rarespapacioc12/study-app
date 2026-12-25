using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;

namespace EventHub.Controllers;

public class ReviewsController : Controller
{
    // #region constructor
    private readonly ApplicationDbContext db;

    public ReviewsController(ApplicationDbContext context)
    {
        db = context;
    }
    // #endregion

    // #region new
    // formularul de adăugare se află în pagina evenimentului (Events/Show)
    [HttpPost]
    public IActionResult New(Review rev)
    {
        rev.Date = DateTime.Now; // data se completează pe server
        try
        {
            db.Reviews.Add(rev);
            db.SaveChanges();
            return Redirect("/Events/Show/" + rev.EventId);
        }
        catch (Exception)
        {
            return Redirect("/Events/Show/" + rev.EventId);
        }
    }
    // #endregion

    // #region edit
    [HttpGet]
    public IActionResult Edit(int id)
    {
        Review? rev = db.Reviews.Find(id);
        if (rev is null)
        {
            return NotFound();
        }
        ViewBag.Review = rev;
        return View();
    }

    [HttpPost]
    public IActionResult Edit(int id, Review requestReview)
    {
        Review? rev = db.Reviews.Find(id);
        if (rev is null)
        {
            return NotFound();
        }
        try
        {
            rev.Content = requestReview.Content;
            db.SaveChanges();
            return Redirect("/Events/Show/" + rev.EventId);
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
        Review? rev = db.Reviews.Find(id);
        if (rev is null)
        {
            return NotFound();
        }
        db.Reviews.Remove(rev);
        db.SaveChanges();
        return Redirect("/Events/Show/" + rev.EventId);
    }
    // #endregion
}
