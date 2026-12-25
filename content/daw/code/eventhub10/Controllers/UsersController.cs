using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

[Authorize(Roles = "Admin")]
public class UsersController : Controller
{
    private readonly ApplicationDbContext db;
    private readonly UserManager<ApplicationUser> _userManager;

    public UsersController(ApplicationDbContext context, UserManager<ApplicationUser> userManager)
    {
        db = context;
        _userManager = userManager;
    }

    // #region index
    [HttpGet]
    public async Task<IActionResult> Index()
    {
        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
            ViewBag.Alert = TempData["messageType"];
        }
        ViewBag.Users = await db.Users.OrderBy(u => u.UserName).ToListAsync();
        return View();
    }
    // #endregion

    // #region editget
    [HttpGet]
    public async Task<IActionResult> Edit(string id)
    {
        ApplicationUser? user = await db.Users.FindAsync(id);
        if (user is null)
        {
            return NotFound();
        }
        user.AllRoles = await GetAllRoles();
        // rolul curent; null pentru un utilizator fără rol
        ViewBag.UserRole = await db.UserRoles
                                   .Where(ur => ur.UserId == id)
                                   .Select(ur => ur.RoleId)
                                   .FirstOrDefaultAsync();
        return View(user);
    }
    // #endregion

    // #region editpost
    [HttpPost]
    public async Task<IActionResult> Edit(string id, ApplicationUser newData, [FromForm] string? newRole)
    {
        ApplicationUser? user = await _userManager.FindByIdAsync(id);
        if (user is null)
        {
            return NotFound();
        }
        IdentityRole? role = newRole is null ? null : await db.Roles.FindAsync(newRole);
        if (role?.Name is null)
        {
            ModelState.AddModelError(string.Empty, "Selectați un rol");
        }
        if (ModelState.IsValid)
        {
            user.UserName = newData.UserName;
            user.Email = newData.Email;
            user.FirstName = newData.FirstName;
            user.LastName = newData.LastName;
            // UpdateAsync actualizează și NormalizedUserName, NormalizedEmail
            var result = await _userManager.UpdateAsync(user);
            if (result.Succeeded)
            {
                // rolul vechi este înlocuit cu cel ales
                await _userManager.RemoveFromRolesAsync(user, await _userManager.GetRolesAsync(user));
                await _userManager.AddToRoleAsync(user, role!.Name!);
                TempData["message"] = "Utilizatorul a fost modificat";
                TempData["messageType"] = "alert-success";
                return RedirectToAction("Index");
            }
            foreach (var error in result.Errors)
            {
                ModelState.AddModelError(string.Empty, error.Description);
            }
        }
        newData.Id = id;
        newData.AllRoles = await GetAllRoles();
        ViewBag.UserRole = newRole;
        return View(newData);
    }
    // #endregion

    // #region delete
    [HttpPost]
    public async Task<IActionResult> Delete(string id)
    {
        ApplicationUser? user = await db.Users
                                        .Include(u => u.Reviews)
                                        .Include(u => u.Events)
                                        .Include(u => u.Agendas)
                                        .FirstOrDefaultAsync(u => u.Id == id);
        if (user is null)
        {
            return NotFound();
        }
        // UserId este opțional, deci ștergerea nu se propagă singură la datele utilizatorului
        db.Reviews.RemoveRange(user.Reviews);
        db.Events.RemoveRange(user.Events);
        db.Agendas.RemoveRange(user.Agendas);
        db.Users.Remove(user);
        await db.SaveChangesAsync();
        TempData["message"] = "Utilizatorul a fost șters";
        TempData["messageType"] = "alert-success";
        return RedirectToAction("Index");
    }
    // #endregion

    // #region roluri
    [NonAction]
    public async Task<IEnumerable<SelectListItem>> GetAllRoles()
    {
        return await db.Roles
                       .OrderBy(r => r.Name)
                       .Select(r => new SelectListItem { Value = r.Id, Text = r.Name })
                       .ToListAsync();
    }
    // #endregion
}
