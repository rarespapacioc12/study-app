using System.ComponentModel.DataAnnotations;

namespace Laborator5.Models;

// #region event
public class Event
{
    [Key]
    public int Id { get; set; }

    public string Title { get; set; } = string.Empty;

    public string Description { get; set; } = string.Empty;

    // data și ora la care are loc evenimentul
    public DateTime Date { get; set; }

    // locul în care are loc evenimentul
    public string Location { get; set; } = string.Empty;
}
// #endregion
