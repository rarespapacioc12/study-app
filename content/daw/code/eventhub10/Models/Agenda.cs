using System.ComponentModel.DataAnnotations;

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
    public virtual ApplicationUser? User { get; set; }

    // relația many-to-many cu Event, prin tabelul asociativ
    public virtual ICollection<EventAgenda> EventAgendas { get; set; } = new List<EventAgenda>();
}
// #endregion
