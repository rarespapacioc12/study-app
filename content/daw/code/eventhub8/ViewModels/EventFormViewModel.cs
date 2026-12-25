using System.ComponentModel.DataAnnotations;
using EventHub.Validations;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace EventHub.ViewModels;

// #region clasa
// doar câmpurile pe care utilizatorul are voie să le completeze
public class EventFormViewModel
{
    [Required(ErrorMessage = "Titlul este obligatoriu")]
    [StringLength(100, ErrorMessage = "Titlul nu poate avea mai mult de 100 de caractere")]
    [MinLength(5, ErrorMessage = "Titlul trebuie să aibă cel puțin 5 caractere")]
    public string Title { get; set; } = string.Empty;

    [Required(ErrorMessage = "Descrierea evenimentului este obligatorie")]
    public string Description { get; set; } = string.Empty;

    [Required(ErrorMessage = "Data evenimentului este obligatorie")]
    [FutureDateValidation]
    public DateTime? Date { get; set; }

    [Required(ErrorMessage = "Locația este obligatorie")]
    public string Location { get; set; } = string.Empty;

    [Required(ErrorMessage = "Categoria este obligatorie")]
    public int? CategoryId { get; set; }

    // lista pentru dropdown stă în ViewModel, nu în entitate
    public IEnumerable<SelectListItem> Categories { get; set; } = Enumerable.Empty<SelectListItem>();
}
// #endregion
