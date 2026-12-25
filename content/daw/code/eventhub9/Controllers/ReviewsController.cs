using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;

namespace EventHub.Controllers;

// #region constructor
[Authorize]
public class ReviewsController : Controller
{
    private readonly ApplicationDbContext db;
    private readonly UserManager<ApplicationUser> _userManager;

    public ReviewsController(ApplicationDbContext context, UserManager<ApplicationUser> userManager)
    {
        db = context;
        _userManager = userManager;
    }
    // #endregion

    // #region verificare
    // recenzia aparține utilizatorului curent sau acesta este administrator
    private bool ArePermisiune(Review rev) =>
        rev.UserId == _userManager.GetUserId(User) || User.IsInRole("Admin");

    private IActionResult Refuz(Review rev, string mesaj)
    {
        TempData["message"] = mesaj;
        TempData["messageType"] = "alert-danger";
        return Redirect("/Events/Show/" + rev.EventId);
    }
    // #endregion

    // adăugarea recenziei se află în EventsController, acțiunea Show cu [HttpPost]

    // #region edit
    [HttpGet]
    public async Task<IActionResult> Edit(int id)
    {
        Review? rev = await db.Reviews.FindAsync(id);
        if (rev is null)
        {
            return NotFound();
        }
        if (!ArePermisiune(rev))
        {
            return Refuz(rev, "Nu aveți dreptul să modificați o recenzie care nu vă aparține");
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
        if (!ArePermisiune(rev))
        {
            return Refuz(rev, "Nu aveți dreptul să modificați o recenzie care nu vă aparține");
        }
        if (ModelState.IsValid)
        {
            rev.Content = requestReview.Content;
            await db.SaveChangesAsync();
            return Redirect("/Events/Show/" + rev.EventId);
        }
        requestReview.EventId = rev.EventId; // pentru linkul „Înapoi la eveniment”
        return View(requestReview);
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
        if (!ArePermisiune(rev))
        {
            return Refuz(rev, "Nu aveți dreptul să ștergeți o recenzie care nu vă aparține");
        }
        db.Reviews.Remove(rev);
        await db.SaveChangesAsync();
        return Redirect("/Events/Show/" + rev.EventId);
    }
    // #endregion
}
