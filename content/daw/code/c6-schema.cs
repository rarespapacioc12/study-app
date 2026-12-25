using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

using var db = new ApplicationDbContext(Db.SqlServer<ApplicationDbContext>());
// fiecare tabel cu cheile lui, așa cum le vede Entity Framework Core
foreach (var t in db.Model.GetEntityTypes().OrderBy(t => t.GetTableName(), StringComparer.Ordinal))
{
    if (t.GetTableName() is not ("Events" or "Reviews" or "Categories" or "AspNetUsers" or "AspNetRoles" or "AspNetUserRoles")) continue;
    var pk = string.Join(", ", t.FindPrimaryKey()!.Properties.Select(p => p.Name));
    var fk = t.GetForeignKeys().Select(f => $"{f.Properties[0].Name} -> {f.PrincipalEntityType.GetTableName()}").Order();
    Console.WriteLine($"{t.GetTableName()}: PK({pk}) {string.Join("; ", fk)}".Trim());
}

// #region solutie
// USERS, ROLES și USER_IN_ROLE vin din Identity: AspNetUsers, AspNetRoles, AspNetUserRoles
public class Category                                    // CATEGORIES
{
    public int Id { get; set; }                          // categ_id (PK)
    public string CategoryName { get; set; } = string.Empty;
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}

public class Event                                       // EVENTS
{
    public int Id { get; set; }                          // event_id (PK)
    public string Title { get; set; } = string.Empty;
    public string Description { get; set; } = string.Empty;
    public DateTime Date { get; set; }
    public string Location { get; set; } = string.Empty;

    public string? UserId { get; set; }                  // user_id (FK): organizatorul
    public virtual IdentityUser? User { get; set; }
    public int CategoryId { get; set; }                  // category_id (FK)
    public virtual Category Category { get; set; } = null!;
    public virtual ICollection<Review> Reviews { get; set; } = new List<Review>();
}

public class Review                                      // REVIEWS
{
    public int Id { get; set; }                          // review_id (PK)
    public string Content { get; set; } = string.Empty;
    public DateTime Date { get; set; }

    public int EventId { get; set; }                     // event_id (FK)
    public virtual Event Event { get; set; } = null!;
    public string? UserId { get; set; }                  // user_id (FK): autorul
    public virtual IdentityUser? User { get; set; }
}
// #endregion

public class ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : IdentityDbContext(options)
{
    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
    public DbSet<Review> Reviews { get; set; }
}
