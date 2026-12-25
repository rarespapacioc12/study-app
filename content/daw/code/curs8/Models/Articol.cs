using System.ComponentModel.DataAnnotations;

namespace Curs8.Models;

// #region clasa
public class Articol
{
    public int Id { get; set; }

    [Required(ErrorMessage = "Titlul este obligatoriu")]
    public string Title { get; set; } = string.Empty;
}
// #endregion
