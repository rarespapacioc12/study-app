using System.ComponentModel.DataAnnotations.Schema;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace EventHub.Models;

// #region clasa
public class ApplicationUser : IdentityUser
{
    public virtual ICollection<Review> Reviews { get; set; } = new List<Review>();
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
    public virtual ICollection<Agenda> Agendas { get; set; } = new List<Agenda>();

    // atribute în plus față de IdentityUser
    public string? FirstName { get; set; }
    public string? LastName { get; set; }

    // rolurile existente, pentru dropdown; nu devine coloană
    [NotMapped]
    public IEnumerable<SelectListItem>? AllRoles { get; set; }
}
// #endregion
