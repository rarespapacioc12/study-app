using Microsoft.AspNetCore.Mvc;

namespace Laborator3.Controllers;

public class StudentsController : Controller
{
    // #region index
    public string Index()
    {
        return "Afișarea tuturor studenților";
    }
    // #endregion

    // #region crud
    public string Show(int? id)
    {
        return "Afișare student cu ID: " + id;
    }

    public string Create()
    {
        return "Creare student în baza de date";
    }

    public string Edit(int? id)
    {
        return "Editare student cu ID: " + id;
    }

    public string Delete(int? id)
    {
        return "Ștergere student cu ID: " + id;
    }
    // #endregion
}
