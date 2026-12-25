using Microsoft.AspNetCore.Mvc;

namespace Curs3.Controllers;

// #region atribute
[Route("evenimente")]
public class EventsController : Controller
{
    // GET /evenimente
    [HttpGet("")]
    public string Index()
    {
        return "Lista tuturor evenimentelor";
    }

    // GET /evenimente/5 (:int acceptă doar numere întregi)
    [HttpGet("{id:int}")]
    public string Show(int id)
    {
        return "Afișarea evenimentului cu ID: " + id;
    }

    // GET /evenimente/new
    [HttpGet("new")]
    public string New()
    {
        return "Formular pentru un eveniment nou";
    }

    // GET /evenimente/categorie/concert
    [HttpGet("categorie/{name}")]
    public string ByCategory(string name)
    {
        return "Evenimentele din categoria: " + name;
    }

    // GET /calendar („/” la început: NU se combină cu ruta clasei)
    [Route("/calendar")]
    public string Calendar()
    {
        return "Calendarul evenimentelor";
    }
}
// #endregion
