using Curs5.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore; // ToListAsync, FirstOrDefaultAsync

namespace Curs5.Controllers;

public class StudentsController : Controller
{
    // #region constructor
    private readonly AppDbContext db;

    // contextul este primit prin Dependency Injection
    public StudentsController(AppDbContext context)
    {
        db = context;
    }
    // #endregion

    // #region index
    // GET /Students/Index
    public async Task<IActionResult> Index()
    {
        var query = from student in db.Students
                    orderby student.Name
                    select student;

        // aici pleacă interogarea; firul de execuție este liber până vine răspunsul
        var students = await query.ToListAsync();
        ViewBag.Students = students;

        return View();
    }
    // #endregion

    // #region show
    // GET /Students/Show/1
    public async Task<IActionResult> Show(int id)
    {
        Student? student = await db.Students.FindAsync(id);

        if (student == null)
        {
            return NotFound();
        }

        ViewBag.Student = student;

        return View();
    }
    // #endregion

    // #region new
    // GET /Students/New: formularul gol
    public IActionResult New()
    {
        return View();
    }

    // POST /Students/New: datele din formular, legate prin model binding
    [HttpPost]
    public async Task<IActionResult> New(Student student)
    {
        try
        {
            db.Students.Add(student);
            await db.SaveChangesAsync();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return View();
        }
    }
    // #endregion

    // #region edit
    // GET /Students/Edit/1: formularul completat cu valorile din baza de date
    public async Task<IActionResult> Edit(int id)
    {
        Student? student = await db.Students.FindAsync(id);

        if (student == null)
        {
            return NotFound();
        }

        ViewBag.Student = student;

        return View();
    }

    // POST /Students/Edit/1: id vine din rută, requestStudent din formular
    [HttpPost]
    public async Task<IActionResult> Edit(int id, Student requestStudent)
    {
        Student? student = await db.Students.FindAsync(id);

        if (student == null)
        {
            return NotFound();
        }

        try
        {
            student.Name = requestStudent.Name;
            student.Email = requestStudent.Email;
            student.CNP = requestStudent.CNP;
            await db.SaveChangesAsync();
            return RedirectToAction("Index");
        }
        catch (Exception)
        {
            return RedirectToAction("Edit", new { id = student.StudentId });
        }
    }
    // #endregion

    // #region delete
    // POST /Students/Delete/1
    [HttpPost]
    public async Task<IActionResult> Delete(int id)
    {
        Student? student = await db.Students.FindAsync(id);

        if (student == null)
        {
            return NotFound();
        }

        db.Students.Remove(student);
        await db.SaveChangesAsync();

        return RedirectToAction("Index");
    }
    // #endregion
}
