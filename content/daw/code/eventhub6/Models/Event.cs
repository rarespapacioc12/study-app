using System.ComponentModel.DataAnnotations;

namespace EventHub.Models;

// #region clasa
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

    // cheia externă: un eveniment aparține unei singure categorii
    [Required(ErrorMessage = "Categoria este obligatorie")]
    public int CategoryId { get; set; }

    // proprietățile de navigare
    public virtual Category Category { get; set; } = null!;
    public virtual ICollection<Review> Reviews { get; set; } = new List<Review>();
}
// #endregion
