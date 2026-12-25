using System.ComponentModel.DataAnnotations;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

Sql<ApplicationDbContext>("one-to-many, varianta 1");
Console.WriteLine("varianta 2 dă aceeași schemă: " + (Db.Migrare<ApplicationDbContext>(true) == Db.Migrare<ContextConventii>(true)));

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

    // partea „many”: aici stă cheia externă
    public int CategoryId { get; set; }
    public virtual Category Category { get; set; } = null!;
}

public class Category
{
    [Key]
    public int Id { get; set; }
    public string CategoryName { get; set; } = string.Empty;

    // partea „one”: colecția, care nu devine coloană
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}
// #endregion

// #region context
// Varianta 1: relația scrisă explicit, cu Fluent API
public class ApplicationDbContext : IdentityDbContext
{
    public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
        : base(options)
    {
    }

    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder);

        modelBuilder.Entity<Event>()
            .HasOne<Category>(e => e.Category)
            .WithMany(c => c.Events)
            .HasForeignKey(e => e.CategoryId);
    }
}
// #endregion

// #region conventii
// Varianta 2: aceleași clase, fără OnModelCreating
public class ContextConventii(DbContextOptions<ContextConventii> options) : IdentityDbContext(options)
{
    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
}
// #endregion
