namespace Curs5.Models;

// #region student
public class Student
{
    public int StudentId { get; set; }
    public string Name { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string CNP { get; set; } = string.Empty;
    public string Address { get; set; } = string.Empty; // proprietatea nouă
}
// #endregion
