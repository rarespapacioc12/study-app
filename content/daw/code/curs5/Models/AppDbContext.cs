using Microsoft.EntityFrameworkCore;

namespace Curs5.Models;

// #region context
public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options)
        : base(options)
    {
    }

    public DbSet<Student> Students { get; set; }
}
// #endregion
