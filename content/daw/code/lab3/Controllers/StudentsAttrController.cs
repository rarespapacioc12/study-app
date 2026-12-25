using Microsoft.AspNetCore.Mvc;

namespace Laborator3.Controllers;

// #region atribute
// Prima parte a URL-ului este „studenti” pentru toate metodele.
[Route("studenti")]
public class StudentsAttrController : Controller
{
    // GET /studenti
    [HttpGet("")]
    public string Index()
    {
        return "Afișarea tuturor studenților (rute prin atribute)";
    }

    // GET /studenti/7 (:int acceptă doar numere întregi)
    [HttpGet("{id:int}")]
    public string Show(int id)
    {
        return "Afișare student cu ID: " + id;
    }

    // GET /studenti/new
    [HttpGet("new")]
    public string Create()
    {
        return "Creare student în baza de date";
    }

    // GET /studenti/7/edit
    [HttpGet("{id:int}/edit")]
    public string Edit(int id)
    {
        return "Editare student cu ID: " + id;
    }

    // GET /studenti/7/delete
    [HttpGet("{id:int}/delete")]
    public string Delete(int id)
    {
        return "Ștergere student cu ID: " + id;
    }

    // GET /studenti/an/2: anul între 1 și 4; /studenti/an: anul 1 (implicit)
    [HttpGet("an/{year:range(1,4)=1}")]
    public string ByYear(int year)
    {
        return "Studenții din anul " + year;
    }
}
// #endregion
