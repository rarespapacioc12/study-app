using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace EventHub.Models;

public class Event
{
    [Key]
    public int Id { get; set; }

    [Required(ErrorMessage = "Titlul este obligatoriu")]
    public string Title { get; set; } = string.Empty;

    [Required(ErrorMessage = "Descrierea evenimentului este obligatorie")]
    public string Description { get; set; } = string.Empty;

    public DateTime Date { get; set; }

    [Required(ErrorMessage = "Locația este obligatorie")]
    public string Location { get; set; } = string.Empty;

    [Required(ErrorMessage = "Categoria este obligatorie")]
    public int CategoryId { get; set; }

    public virtual Category Category { get; set; } = null!;
    public virtual ICollection<Review> Reviews { get; set; } = new List<Review>();

    // #region categ
    // lista din care se alege categoria; nu devine coloană în baza de date
    [NotMapped]
    public IEnumerable<SelectListItem> Categ { get; set; } = Enumerable.Empty<SelectListItem>();
    // #endregion
}
