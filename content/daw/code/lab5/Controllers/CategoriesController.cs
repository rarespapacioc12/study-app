using Laborator5.Models;
using Microsoft.AspNetCore.Mvc;

namespace Laborator5.Controllers;

public class CategoriesController : Controller
{
    // #region constructor
    private readonly AppDbContext _db;

    // contextul este primit prin Dependency Injection
    public CategoriesController(AppDbContext context)
    {
        _db = context;
    }
    // #endregion

    // #region index
    // GET /Categories/Index
    public IActionResult Index()
    {
        var categories = from category in _db.Categories
                         orderby category.CategoryName
                         select category;

        ViewBag.Categories = categories;

        return View();
    }
    // #endregion

    // #region show
    // GET /Categories/Show/1
    public IActionResult Show(int id)
    {
        Category? category = _db.Categories.Find(id);

        if (category == null)
        {
            return NotFound();
        }

        ViewBag.Category = category;

        return View();
    }
    // #endregion

    // #region new
    // GET /Categories/New: formularul gol
    public IActionResult New()
    {
        return View();
    }

    // POST /Categories/New: datele din formular, legate prin model binding
    [HttpPost]
    public IActionResult New(Category category)
    {
        try
        {
            _db.Categories.Add(category);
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
    // GET /Categories/Edit/1: formularul completat cu valorile din baza de date
    public IActionResult Edit(int id)
    {
        Category? category = _db.Categories.Find(id);

        if (category == null)
        {
            return NotFound();
        }

        ViewBag.Category = category;

        return View();
    }

    // POST /Categories/Edit/1: id vine din rută, requestCategory din formular
    [HttpPost]
    public IActionResult Edit(int id, Category requestCategory)
    {
        Category? category = _db.Categories.Find(id);

        if (category == null)
        {
            return NotFound();
        }

        try
        {
            category.CategoryName = requestCategory.CategoryName;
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
    // POST /Categories/Delete/1
    [HttpPost]
    public IActionResult Delete(int id)
    {
        Category? category = _db.Categories.Find(id);

        if (category == null)
        {
            return NotFound();
        }

        _db.Categories.Remove(category);
        _db.SaveChanges();

        return RedirectToAction("Index");
    }
    // #endregion
}
