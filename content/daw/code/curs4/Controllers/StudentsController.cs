using Curs4.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs4.Controllers;

public class StudentsController : Controller
{
    // #region index
    // GET: lista tuturor studenților; datele se trimit către View
    public IActionResult Index()
    {
        ViewBag.Message = "Lista studenților";
        ViewBag.StudentsCount = 25;
        return View();
    }
    // #endregion

    // #region show
    // GET: vizualizarea unui student
    public IActionResult Show(int id)
    {
        ViewBag.Id = id;
        return View();
    }
    // #endregion

    // #region new
    // GET: se afișează formularul de creare
    public IActionResult New()
    {
        return View();
    }

    // POST: se primesc datele din formular
    [HttpPost]
    public IActionResult New(Student student)
    {
        // cod creare student; baza de date ar da ID-ul nou, aici îl simulăm
        student.Id = 26;
        return Redirect("/students/show/" + student.Id);
    }
    // #endregion

    // #region edit
    // GET: formularul de editare
    public IActionResult Edit(int id)
    {
        ViewBag.Id = id;
        return View();
    }

    // POST: se trimit modificările la server
    [HttpPost]
    public IActionResult Edit(Student student)
    {
        // cod modificare date student
        return RedirectToRoute("students_show", new { id = student.Id });
    }
    // #endregion

    // #region delete
    [HttpPost]
    public IActionResult Delete(int id)
    {
        // cod ștergere student din baza de date
        return RedirectToRoute("students_index");
    }
    // #endregion
}
