using Microsoft.AspNetCore.Identity;

namespace EventHub.Models;

// #region clasa
// PASUL 1: useri și roluri
public class ApplicationUser : IdentityUser
{
    // un user poate posta mai multe recenzii
    public virtual ICollection<Review> Reviews { get; set; } = new List<Review>();

    // un user (organizator) poate publica mai multe evenimente
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}
// #endregion
