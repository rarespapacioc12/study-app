using Curs8.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs8.Controllers;

// #region controller
public class StudentsController : Controller
{
    [HttpGet]
    public IActionResult New() => View(new Student());

    [HttpPost]
    public IActionResult New(Student student)
    {
        if (ModelState.IsValid)
        {
            return Content("Studentul " + student.Name + " este valid");
        }
        return View(student);
    }
}
// #endregion
