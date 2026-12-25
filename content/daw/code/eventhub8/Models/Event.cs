using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;
using EventHub.Validations;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace EventHub.Models;

public class Event : IValidatableObject
{
    // #region proprietati
    [Key]
    public int Id { get; set; }

    [Required(ErrorMessage = "Titlul este obligatoriu")]
    [StringLength(100, ErrorMessage = "Titlul nu poate avea mai mult de 100 de caractere")]
    [MinLength(5, ErrorMessage = "Titlul trebuie să aibă cel puțin 5 caractere")]
    public string Title { get; set; } = string.Empty;

    [Required(ErrorMessage = "Descrierea evenimentului este obligatorie")]
    public string Description { get; set; } = string.Empty;

    // DateTime? și int?: un câmp gol devine null, iar [Required] își afișează mesajul
    [Required(ErrorMessage = "Data evenimentului este obligatorie")]
    [FutureDateValidation]
    public DateTime? Date { get; set; }

    [Required(ErrorMessage = "Locația este obligatorie")]
    public string Location { get; set; } = string.Empty;

    [Required(ErrorMessage = "Categoria este obligatorie")]
    public int? CategoryId { get; set; }

    // formularul nu trimite categoria, deci proprietatea de navigare este opțională
    public virtual Category? Category { get; set; }

    public virtual ICollection<Review> Reviews { get; set; } = new List<Review>();

    [NotMapped]
    public IEnumerable<SelectListItem> Categ { get; set; } = Enumerable.Empty<SelectListItem>();
    // #endregion

    // #region validate
    // regulă care folosește mai multe proprietăți (Curs 8 – IValidatableObject)
    public IEnumerable<ValidationResult> Validate(ValidationContext validationContext)
    {
        if (Location.Trim().Equals("Online", StringComparison.OrdinalIgnoreCase)
            && !Description.Contains("https://"))
        {
            yield return new ValidationResult(
                "Pentru un eveniment online, descrierea trebuie să conțină linkul de participare (https://...)",
                new[] { nameof(Description) });
        }
    }
    // #endregion
}
