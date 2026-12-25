using Microsoft.EntityFrameworkCore;

using (var db = new Obligatoriu(Db.SqlServer<Obligatoriu>())) Afiseaza("int CategoryId", db, "Event");
using (var db = new Optional(Db.SqlServer<Optional>())) Afiseaza("int? CategoryId", db, "EventOptional");

var optiuni = Db.Memorie<Optional>();
using (var db = new Optional(optiuni))
{
    db.Categories.Add(new CategoryOptional { CategoryName = "Concert", Events = { new EventOptional { Title = "Primul" } } });
    db.SaveChanges();
}
using (var db = new Optional(optiuni))
{
    // #region neincarcate
    // evenimentele nu sunt încărcate: cheia externă blochează ștergerea
    db.Categories.Remove(db.Categories.Find(1)!);
    try { db.SaveChanges(); }
    catch (DbUpdateException e) { Console.WriteLine("fără Include: " + e.InnerException!.Message); }
    // #endregion
}
using (var db = new Optional(optiuni))
{
    // #region incarcate
    // evenimentele sunt încărcate: CategoryId devine null, apoi categoria se șterge
    db.Categories.Remove(db.Categories.Include(c => c.Events).First(c => c.Id == 1));
    db.SaveChanges();
    var ev = db.Events.Single();
    Console.WriteLine($"cu Include: {db.Categories.Count()} categorii, {ev.Title} are CategoryId {ev.CategoryId?.ToString() ?? "null"}");
    // #endregion
}

static void Afiseaza(string titlu, DbContext db, string entitate)
{
    var fk = db.Model.FindEntityType(entitate)!.GetForeignKeys().Single();
    Console.WriteLine($"{titlu}: {fk.DeleteBehavior}");
    Console.WriteLine(db.Database.GenerateCreateScript().Split('\n').First(l => l.Contains("FOREIGN KEY")).Trim());
}

// #region modele
public class CategoryOptional
{
    public int Id { get; set; }
    public string CategoryName { get; set; } = string.Empty;
    public virtual ICollection<EventOptional> Events { get; set; } = new List<EventOptional>();
}

public class EventOptional
{
    public int Id { get; set; }
    public string Title { get; set; } = string.Empty;

    // cheia externă opțională: int? și proprietate de navigare care poate fi null
    public int? CategoryId { get; set; }
    public virtual CategoryOptional? Category { get; set; }
}
// #endregion

public class Category
{
    public int Id { get; set; }
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}
public class Event
{
    public int Id { get; set; }
    public int CategoryId { get; set; }
    public virtual Category Category { get; set; } = null!;
}
public class Obligatoriu(DbContextOptions<Obligatoriu> options) : DbContext(options)
{
    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
}
public class Optional(DbContextOptions<Optional> options) : DbContext(options)
{
    public DbSet<EventOptional> Events { get; set; }
    public DbSet<CategoryOptional> Categories { get; set; }
}
