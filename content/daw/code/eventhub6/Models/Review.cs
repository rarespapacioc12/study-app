using System.ComponentModel.DataAnnotations;

namespace EventHub.Models;

// #region clasa
public class Review
{
    [Key]
    public int Id { get; set; }

    [Required(ErrorMessage = "Conținutul recenziei este obligatoriu")]
    public string Content { get; set; } = string.Empty;

    public DateTime Date { get; set; }

    // cheia externă: o recenzie aparține unui singur eveniment
    public int EventId { get; set; }
    public virtual Event Event { get; set; } = null!;
}
// #endregion
