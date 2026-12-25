using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Diagnostics;

bool jurnal = false;
// afișează fiecare comandă trimisă la baza de date
var optiuni = Db.Memorie<ApplicationDbContext>(config: o => o.LogTo(
    m => { if (jurnal) Console.WriteLine("   SQL: " + m[(m.IndexOf("']") + 2)..].Trim().Split('\n')[0].Trim()); }, [RelationalEventId.CommandExecuting]));
using (var db = new ApplicationDbContext(optiuni))
{
    var c = new Category { CategoryName = "Workshop" };
    db.Events.Add(new Event { Title = "Git", Date = new(2026, 12, 3), Category = c });
    db.SaveChanges();
    db.Events.Add(new Event { Title = "MVC", Date = new(2026, 11, 5), Category = c });
    db.SaveChanges();
}
jurnal = true;

using (var db = new ApplicationDbContext(optiuni))
{
    // #region executie
    // se construiește interogarea: nu se execută
    var query = db.Events
                  .Include(e => e.Category)
                  .OrderBy(e => e.Date);
    Console.WriteLine("interogare construită");

    // interogarea se execută aici
    var events = await query.ToListAsync();
    Console.WriteLine("listă cu " + events.Count + " evenimente");
    // #endregion
}

using (var db = new ApplicationDbContext(optiuni))
{
    // #region tracker
    Event? ev = await db.Events.FindAsync(1);          // caută după cheia primară
    Console.WriteLine(db.Entry(ev!).State);            // Unchanged

    var acelasi = await db.Events.FindAsync(1);        // fără SQL: obiectul este deja încărcat
    Console.WriteLine(ReferenceEquals(ev, acelasi));

    ev!.Title = "Git și GitHub";
    Console.WriteLine(db.Entry(ev).State);             // Modified
    await db.SaveChangesAsync();                       // UPDATE
    Console.WriteLine(db.Entry(ev).State);             // din nou Unchanged

    db.Events.Remove(ev);
    Console.WriteLine(db.Entry(ev).State);             // Deleted
    var nou = new Event { Title = "Docker", CategoryId = 1 };
    db.Events.Add(nou);
    Console.WriteLine(db.Entry(nou).State);            // Added
    await db.SaveChangesAsync();                       // DELETE și INSERT

    Console.WriteLine(await db.Events.FindAsync(99) is null);
    // #endregion
}

public class Event
{
    public int Id { get; set; }
    public string Title { get; set; } = string.Empty;
    public DateTime Date { get; set; }
    public int CategoryId { get; set; }
    public virtual Category Category { get; set; } = null!;
}
public class Category
{
    public int Id { get; set; }
    public string CategoryName { get; set; } = string.Empty;
    public virtual ICollection<Event> Events { get; set; } = new List<Event>();
}
// #region dbset
public class ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : DbContext(options)
{
    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
}
// #endregion
