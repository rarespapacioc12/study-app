using EventHub.Data;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Controllers;

// Cererile din Curs 6; rezultatul se vede în browser, în format JSON.
public class CereriController(ApplicationDbContext db) : Controller
{
    // #region categorie
    // /Cereri/Categorie: evenimentele împreună cu categoria din care fac parte
    public IActionResult Categorie()
    {
        var query = db.Events.Include("Category");
        // aceeași interogare, verificată la compilare:
        // var query = db.Events.Include(e => e.Category);
        return Json(query);
    }
    // #endregion

    // #region recenzii
    // /Cereri/Recenzii: titlul, numele categoriei și recenziile fiecărui eveniment
    public IActionResult Recenzii()
    {
        var query = from item in db.Events.Include("Category")
                                          .Include("Reviews")
                    select new
                    {
                        EventTitle = item.Title,
                        CategoryTitle = item.Category.CategoryName,
                        Reviews = (from rev in item.Reviews
                                   select new
                                   {
                                       ReviewContent = rev.Content,
                                       ReviewDate = rev.Date
                                   })
                    };
        return Json(query);
    }
    // #endregion

    // #region faracategorie
    // /Cereri/FaraCategorie: Category nu mai apare în select, deci nici în SQL
    public IActionResult FaraCategorie()
    {
        var query = from item in db.Events.Include("Category")
                                          .Include("Reviews")
                    select new
                    {
                        EventTitle = item.Title,
                        Reviews = (from rev in item.Reviews
                                   select new
                                   {
                                       ReviewContent = rev.Content,
                                       ReviewDate = rev.Date
                                   })
                    };
        // Content: textul SQL, ca să poată fi comparat cu cel de la Recenzii
        return Content(query.ToQueryString());
    }
    // #endregion

    // #region grupare
    // /Cereri/Grupare: numărul de evenimente din fiecare categorie folosită
    public IActionResult Grupare()
    {
        var query = from ev in db.Events
                    group ev by new { ev.CategoryId, ev.Category.CategoryName } into groupedEvents
                    select new
                    {
                        CategoryId = groupedEvents.Key.CategoryId,
                        CategoryName = groupedEvents.Key.CategoryName,
                        EventsCount = groupedEvents.Count()
                    };
        return Json(query);
    }
    // #endregion

    // #region toate
    // /Cereri/Toate: toate categoriile, inclusiv cele fără evenimente
    public IActionResult Toate()
    {
        var query = from category in db.Categories
                    select new
                    {
                        CategoryId = category.Id,
                        CategoryName = category.CategoryName,
                        EventsCount = category.Events.Count(),
                        CategoryEvents = from ev in category.Events
                                         select new
                                         {
                                             EventTitle = ev.Title,
                                             EventDate = ev.Date
                                         }
                    };
        return Json(query);
    }
    // #endregion
}
