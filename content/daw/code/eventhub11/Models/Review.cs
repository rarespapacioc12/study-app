using System.ComponentModel.DataAnnotations;

namespace EventHub.Models;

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

    // #region user
    // PASUL 6: o recenzie este postată de un user
    // valoarea se setează în Controller, din contul autentificat (nu din formular)
    public string? UserId { get; set; }
    public virtual ApplicationUser? User { get; set; }
    // #endregion

    // #region sentiment
    // rămân null dacă analiza nu reușește
    public string? SentimentLabel { get; set; }        // positive, neutral, negative
    public double? SentimentConfidence { get; set; }   // între 0.0 și 1.0
    public DateTime? SentimentAnalyzedAt { get; set; } // data și ora analizei
    // #endregion
}
