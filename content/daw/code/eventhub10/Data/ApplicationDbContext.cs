using EventHub.Models;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Data;

// #region context
public class ApplicationDbContext : IdentityDbContext<ApplicationUser>
{
    public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : base(options)
    {
    }

    public DbSet<Event> Events { get; set; }
    public DbSet<Category> Categories { get; set; }
    public DbSet<Review> Reviews { get; set; }
    public DbSet<Agenda> Agendas { get; set; }
    public DbSet<EventAgenda> EventAgendas { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // primul apel: configurează tabelele Identity
        base.OnModelCreating(modelBuilder);

        // cheia primară compusă
        modelBuilder.Entity<EventAgenda>()
            .HasKey(ea => new { ea.EventId, ea.AgendaId });

        // relațiile cu Event și Agenda
        modelBuilder.Entity<EventAgenda>()
            .HasOne(ea => ea.Event)
            .WithMany(ev => ev.EventAgendas)
            .HasForeignKey(ea => ea.EventId);

        modelBuilder.Entity<EventAgenda>()
            .HasOne(ea => ea.Agenda)
            .WithMany(a => a.EventAgendas)
            .HasForeignKey(ea => ea.AgendaId);
    }
}
// #endregion
