namespace EventHub.Models;

// #region clasa
// tabelul asociativ; cheia primară compusă se configurează în ApplicationDbContext
public class EventAgenda
{
    public int EventId { get; set; }
    public int AgendaId { get; set; }

    public virtual Event? Event { get; set; }
    public virtual Agenda? Agenda { get; set; }

    // data și ora la care evenimentul a fost adăugat în agendă
    public DateTime AddedDate { get; set; }
}
// #endregion
