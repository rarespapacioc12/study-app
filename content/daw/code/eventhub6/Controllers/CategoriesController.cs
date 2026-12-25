using EventHub.Data;
using EventHub.Models;
using Microsoft.AspNetCore.Mvc;

namespace EventHub.Controllers;

// #region crud
public class CategoriesController : Controller
{
    private readonly ApplicationDbContext db;

    public CategoriesController(ApplicationDbContext context)
    {
        db = context;
    }

    [HttpGet]
    public IActionResult Index()
    {
        ViewBag.Categories = db.Categories.OrderBy(c => c.CategoryName);
        return View();
    }

    [HttpGet]
    public IActionResult Show(int id)
    {
        Category? category = db.Categories.Find(id);
        if (category is null)
        {
            return NotFound();
        }
        ViewBag.Category = category;
        return View();
    }

    [HttpGet]
    public IActionResult New()
    {
        return View();
    }

    [HttpPost]
    public IActionResult New(Category cat)
    {
        try
        {
            db.Categories.Add(cat);
            db.SaveChanges();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return RedirectToAction("New");
        }
    }

    [HttpGet]
    public IActionResult Edit(int id)
    {
        Category? category = db.Categories.Find(id);
        if (category is null)
        {
            return NotFound();
        }
        ViewBag.Category = category;
        return View();
    }

    [HttpPost]
    public IActionResult Edit(int id, Category requestCategory)
    {
        Category? category = db.Categories.Find(id);
        if (category is null)
        {
            return NotFound();
        }
        try
        {
            category.CategoryName = requestCategory.CategoryName;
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
        Category? category = db.Categories.Find(id);
        if (category is null)
        {
            return NotFound();
        }
        db.Categories.Remove(category); // evenimentele categoriei se șterg în cascadă
        db.SaveChanges();
        return RedirectToAction("Index");
    }
    // #endregion
}
