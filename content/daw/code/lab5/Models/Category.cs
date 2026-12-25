using System.ComponentModel.DataAnnotations;

namespace Laborator5.Models;

// #region category
public class Category
{
    [Key]
    public int Id { get; set; }

    public string CategoryName { get; set; } = string.Empty;
}
// #endregion
