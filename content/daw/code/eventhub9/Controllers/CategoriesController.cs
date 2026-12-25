using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

// #region controller
[Authorize(Roles = "Admin")] // doar administratorul lucrează cu categoriile
public class CategoriesController : Controller
{
    private readonly ApplicationDbContext db;

    public CategoriesController(ApplicationDbContext context)
    {
        db = context;
    }

    [HttpGet]
    public async Task<IActionResult> Index()
    {
        if (TempData.ContainsKey("message"))
        {
            ViewBag.Message = TempData["message"];
        }
        ViewBag.Categories = await db.Categories.OrderBy(c => c.CategoryName).ToListAsync();
        return View();
    }

    [HttpGet]
    public async Task<IActionResult> Show(int id)
    {
        Category? category = await db.Categories.FindAsync(id);
        if (category is null)
        {
            return NotFound();
        }
        return View(category);
    }

    [HttpGet]
    public IActionResult New()
    {
        return View(new Category());
    }

    [HttpPost]
    public async Task<IActionResult> New(Category cat)
    {
        if (ModelState.IsValid)
        {
            db.Categories.Add(cat);
            await db.SaveChangesAsync();
            TempData["message"] = "Categoria a fost adăugată";
            return RedirectToAction("Index");
        }
        return View(cat);
    }

    [HttpGet]
    public async Task<IActionResult> Edit(int id)
    {
        Category? category = await db.Categories.FindAsync(id);
        if (category is null)
        {
            return NotFound();
        }
        return View(category);
    }

    [HttpPost]
    public async Task<IActionResult> Edit(int id, Category requestCategory)
    {
        Category? category = await db.Categories.FindAsync(id);
        if (category is null)
        {
            return NotFound();
        }
        if (ModelState.IsValid)
        {
            category.CategoryName = requestCategory.CategoryName;
            await db.SaveChangesAsync();
            TempData["message"] = "Categoria a fost modificată";
            return RedirectToAction("Index");
        }
        return View(requestCategory);
    }

    [HttpPost]
    public async Task<IActionResult> Delete(int id)
    {
        Category? category = await db.Categories.FindAsync(id);
        if (category is null)
        {
            return NotFound();
        }
        db.Categories.Remove(category);
        await db.SaveChangesAsync();
        TempData["message"] = "Categoria a fost ștearsă";
        return RedirectToAction("Index");
    }
}
// #endregion
