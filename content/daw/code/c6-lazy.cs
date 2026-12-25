using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Diagnostics;

int interogari = 0;
// UseLazyLoadingProxies() se apelează la configurarea contextului; într-o aplicație web, în Program.cs
var optiuni = Db.Memorie<AppDbContext>(config: o => o
    .UseLazyLoadingProxies()
    .LogTo(_ => interogari++, [RelationalEventId.CommandExecuting]));

using (var db = new AppDbContext(optiuni))
{
    for (int i = 1; i <= 5; i++)
        db.Events.Add(new Event { Title = "Evenimentul " + i, Category = new Category { CategoryName = "Categoria " + i } });
    db.SaveChanges();
}

using (var db = new AppDbContext(optiuni))
{
    interogari = 0;
    // #region lazy
    // lazy loading activat, fără Include
    var events = db.Events.ToList(); // 1 interogare (evenimentele)
    foreach (var ev in events)
    {
        // prima folosire a proprietății Category trimite încă o interogare
        Console.WriteLine(ev.Title + " – " + ev.Category.CategoryName);
    }
    // #endregion
    Console.WriteLine($"lazy loading: {interogari} interogări");
}

using (var db = new AppDbContext(optiuni))
{
    interogari = 0;
    // #region include
    // eager loading: o singură interogare, cu INNER JOIN
    var events = db.Events.Include(e => e.Category).ToList();
    foreach (var ev in events)
    {
        Console.WriteLine(ev.Title + " – " + ev.Category.CategoryName);
    }
    // #endregion
    Console.WriteLine($"Include: {interogari} interogare");
}

using (var db = new AppDbContext(optiuni))
{
    interogari = 0;
    // #region proiectie
    // proiecție: tot o interogare, doar cu coloanele folosite
    var titluri = db.Events.Select(e => new { e.Title, e.Category.CategoryName }).ToList();
    // #endregion
    Console.WriteLine($"proiecție: {interogari} interogare, {titluri.Count} rânduri");
}

public class Event
{
    public int Id { get; set; }
    public string Title { get; set; } = string.Empty;
    public int CategoryId { get; set; }
    public virtual Category Category { get; set; } = null!; // virtual: necesar pentru proxy
}

public class Category
{
    public int Id { get; set; }
    public string CategoryName { get; set; } = string.Empty;
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}

public class AppDbContext(DbContextOptions<AppDbContext> options) : DbContext(options)
{
    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
}
