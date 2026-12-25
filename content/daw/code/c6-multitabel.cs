using System.ComponentModel.DataAnnotations;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

Sql<ApplicationDbContext>("many-to-many, varianta 1");

using var db = new ApplicationDbContext(Db.Memorie<ApplicationDbContext>());
// #region folosire
var concert = new Category { CategoryName = "Concert" };
var caritabil = new Category { CategoryName = "Caritabil" };
var ev = new Event { Title = "Concert de binefacere" };
db.AddRange(concert, caritabil, ev);
db.SaveChanges();

// legătura este un rând în tabelul asociativ
db.EventCategories.Add(new EventCategory { EventId = ev.Id, CategoryId = concert.Id });
db.EventCategories.Add(new EventCategory { EventId = ev.Id, CategoryId = caritabil.Id });
db.SaveChanges();

// de la eveniment la categorii: prin tabelul asociativ
var nume = db.EventCategories
             .Where(ec => ec.EventId == ev.Id)
             .Select(ec => ec.Category!.CategoryName)
             .OrderBy(n => n)
             .ToList();
Console.WriteLine(string.Join(", ", nume));
// #endregion

db.ChangeTracker.Clear();
db.EventCategories.Add(new EventCategory { EventId = ev.Id, CategoryId = concert.Id });
try { db.SaveChanges(); } catch (DbUpdateException e) { Console.WriteLine("a doua oară aceeași pereche: " + e.InnerException!.Message); }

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

    public virtual ICollection<EventCategory> EventCategories { get; set; } = new List<EventCategory>();
}

public class Category
{
    [Key]
    public int Id { get; set; }
    public string CategoryName { get; set; } = string.Empty;

    public virtual ICollection<EventCategory> EventCategories { get; set; } = new List<EventCategory>();
}

// tabelul asociativ
public class EventCategory
{
    public int EventId { get; set; }
    public int CategoryId { get; set; }
    public virtual Event? Event { get; set; }
    public virtual Category? Category { get; set; }
}
// #endregion

// #region context
public class ApplicationDbContext : IdentityDbContext
{
    public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
        : base(options)
    {
    }

    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
    public DbSet<EventCategory> EventCategories { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder); // primul: configurează tabelele Identity

        // cheia primară compusă
        modelBuilder.Entity<EventCategory>()
            .HasKey(ec => new { ec.EventId, ec.CategoryId });

        // cele două relații one-to-many (cheile externe)
        modelBuilder.Entity<EventCategory>()
            .HasOne(ec => ec.Event)
            .WithMany(e => e.EventCategories)
            .HasForeignKey(ec => ec.EventId);

        modelBuilder.Entity<EventCategory>()
            .HasOne(ec => ec.Category)
            .WithMany(c => c.EventCategories)
            .HasForeignKey(ec => ec.CategoryId);
    }
}
// #endregion
