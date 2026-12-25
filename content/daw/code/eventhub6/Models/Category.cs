using System.ComponentModel.DataAnnotations;

namespace EventHub.Models;

// #region clasa
public class Category
{
    [Key]
    public int Id { get; set; }

    [Required(ErrorMessage = "Numele categoriei este obligatoriu")]
    public string CategoryName { get; set; } = string.Empty;

    // o categorie conține mai multe evenimente
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}
// #endregion
