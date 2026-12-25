using System.Diagnostics;
using Curs3.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs3.Controllers;

public class HomeController : Controller
{
    public IActionResult Index()
    {
        return View();
    }

    public IActionResult Privacy()
    {
        return View();
    }

    // #region verify
    public int Verify(int id)
    {
        return id;
    }
    // #endregion

    // #region verifydigits
    public string VerifyDigits(int id)
    {
        return "VerifyDigits " + id;
    }
    // #endregion

    [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
    public IActionResult Error()
    {
        return View(new ErrorViewModel { RequestId = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
    }
}
