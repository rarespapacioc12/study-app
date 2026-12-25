using System.ComponentModel.DataAnnotations;

namespace Curs8.Models;

// #region clasa
public class Student
{
    [Key]
    public int Id { get; set; }

    [Required(ErrorMessage = "Numele studentului este obligatoriu")]
    public string Name { get; set; } = string.Empty;

    [Required(ErrorMessage = "Câmpul e-mail este obligatoriu")]
    [EmailAddress(ErrorMessage = "Adresa de e-mail nu este validă")]
    public string Email { get; set; } = string.Empty;

    [MinLength(13, ErrorMessage = "Lungimea minimă trebuie să fie de 13 caractere")]
    [MaxLength(13, ErrorMessage = "Lungimea maximă trebuie să fie de 13 caractere")]
    [Required(ErrorMessage = "CNP-ul este obligatoriu")]
    public string CNP { get; set; } = string.Empty;

    [StringLength(50, ErrorMessage = "Adresa nu poate avea mai mult de 50 de caractere")]
    [Required(ErrorMessage = "Adresa este obligatorie")]
    public string Address { get; set; } = string.Empty;
}
// #endregion
