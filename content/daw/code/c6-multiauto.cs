using System.ComponentModel.DataAnnotations;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

Sql<ApplicationDbContext>("many-to-many, varianta 2");

using var db = new ApplicationDbContext(Db.Memorie<ApplicationDbContext>());
// #region folosire
var ev = new Event { Title = "Concert de binefacere" };
// legătura se face prin colecție; tabelul asociativ nu apare în cod
ev.Categories.Add(new Category { CategoryName = "Concert" });
ev.Categories.Add(new Category { CategoryName = "Caritabil" });
db.Events.Add(ev);
db.SaveChanges();

var citit = db.Events.Include(e => e.Categories).First();
Console.WriteLine(string.Join(", ", citit.Categories.Select(c => c.CategoryName).Order()));
// #endregion

// Afișează comenzile SQL care creează tabelele proprii (fără cele Identity).
static void Sql<T>(string titlu) where T : DbContext
{
    Console.WriteLine("-- " + titlu);
    var comenzi = Db.Migrare<T>(sql: true).Replace("\r", "").Split(";\n").Where(c => c.Trim() != "" && !c.Contains("AspNet"));
    foreach (var c in comenzi) Console.WriteLine(c.Trim().TrimEnd(';') + ";");
}

// #region modele
public class Event
{
    [Key]
    public int Id { get; set; }
    public string Title { get; set; } = string.Empty;

    public virtual ICollection<Category> Categories { get; set; } = new List<Category>();
}

public class Category
{
    [Key]
    public int Id { get; set; }
    public string CategoryName { get; set; } = string.Empty;

    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}
// #endregion

public class ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : IdentityDbContext(options)
{
    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
}
