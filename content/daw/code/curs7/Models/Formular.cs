namespace EventHub.Models;

// #region clasa
// câte o proprietate pentru fiecare fel de câmp; nu este tabel în baza de date
public class Formular
{
    public int Id { get; set; }
    public string Titlu { get; set; } = string.Empty;
    public string Descriere { get; set; } = string.Empty;
    public int Locuri { get; set; }
    public decimal Pret { get; set; }
    public DateTime Data { get; set; }
    public bool EstePublic { get; set; }
    public string Tip { get; set; } = string.Empty;
    public string Parola { get; set; } = string.Empty;
    public int CategoryId { get; set; }                       // o singură categorie
    public List<int> CategoryIds { get; set; } = new List<int>(); // mai multe categorii
}
// #endregion
