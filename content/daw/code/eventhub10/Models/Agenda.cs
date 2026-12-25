using System.ComponentModel.DataAnnotations;
using Microsoft.AspNetCore.Mvc.ModelBinding;

namespace EventHub.Models;

// #region clasa
public class Agenda
{
    [Key]
    public int Id { get; set; }

    [Required(ErrorMessage = "Numele agendei este obligatoriu")]
    public string Name { get; set; } = string.Empty;

    // utilizatorul care a creat agenda; se setează în Controller, din contul autentificat
    public string? UserId { get; set; }
    // [BindNever]: proprietățile de navigare nu se completează din cerere
    [BindNever]
    public virtual ApplicationUser? User { get; set; }

    // relația many-to-many cu Event, prin tabelul asociativ
    [BindNever]
    public virtual ICollection<EventAgenda> EventAgendas { get; set; } = new List<EventAgenda>();
}
// #endregion
