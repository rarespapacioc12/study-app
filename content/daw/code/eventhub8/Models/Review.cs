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

    public int EventId { get; set; }

    // formularul trimite doar EventId, deci proprietatea de navigare este opțională
    public virtual Event? Event { get; set; }
}
// #endregion
