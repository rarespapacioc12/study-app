using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;

namespace EventHub.Controllers;

public class ReviewsController : Controller
{
    private readonly ApplicationDbContext db;

    public ReviewsController(ApplicationDbContext context)
    {
        db = context;
    }

    // #region new
    [HttpPost]
    public async Task<IActionResult> New(Review rev)
    {
        rev.Date = DateTime.Now; // data se completează pe server
        try
        {
            db.Reviews.Add(rev);
            await db.SaveChangesAsync();
        }
        catch (Exception)
        {
            TempData["message"] = "Recenzia nu a putut fi salvată";
        }
        return Redirect("/Events/Show/" + rev.EventId);
    }
    // #endregion

    // #region edit
    [HttpGet]
    public async Task<IActionResult> Edit(int id)
    {
        Review? rev = await db.Reviews.FindAsync(id);
        if (rev is null)
        {
            return NotFound();
        }
        return View(rev);
    }

    [HttpPost]
    public async Task<IActionResult> Edit(int id, Review requestReview)
    {
        Review? rev = await db.Reviews.FindAsync(id);
        if (rev is null)
        {
            return NotFound();
        }
        try
        {
            rev.Content = requestReview.Content;
            await db.SaveChangesAsync();
            return Redirect("/Events/Show/" + rev.EventId);
        }
        catch (Exception)
        {
            requestReview.EventId = rev.EventId; // pentru linkul „Înapoi la eveniment”
            return View(requestReview);
        }
    }
    // #endregion

    // #region delete
    [HttpPost]
    public async Task<IActionResult> Delete(int id)
    {
        Review? rev = await db.Reviews.FindAsync(id);
        if (rev is null)
        {
            return NotFound();
        }
        db.Reviews.Remove(rev);
        await db.SaveChangesAsync();
        return Redirect("/Events/Show/" + rev.EventId);
    }
    // #endregion
}
