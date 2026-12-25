using EventHub.Data;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;

namespace EventHub.Models;

// #region clasa
// PASUL 4: rolurile și utilizatorii inițiali
public static class SeedData
{
    public static void Initialize(IServiceProvider serviceProvider)
    {
        using (var context = new ApplicationDbContext(
            serviceProvider.GetRequiredService<DbContextOptions<ApplicationDbContext>>()))
        {
            // dacă există deja roluri, datele au fost introduse la o rulare anterioară
            if (context.Roles.Any())
            {
                return;
            }

            // rolurile
            context.Roles.AddRange(
                new IdentityRole { Id = "2c5e174e-3b0e-446f-86af-483d56fd7210", Name = "Admin", NormalizedName = "ADMIN" },
                new IdentityRole { Id = "2c5e174e-3b0e-446f-86af-483d56fd7211", Name = "Organizer", NormalizedName = "ORGANIZER" },
                new IdentityRole { Id = "2c5e174e-3b0e-446f-86af-483d56fd7212", Name = "User", NormalizedName = "USER" });

            // în bază se salvează doar hash-ul parolei
            var hasher = new PasswordHasher<ApplicationUser>();

            // câte un utilizator pentru fiecare rol
            context.Users.AddRange(
                new ApplicationUser
                {
                    Id = "8e445865-a24d-4543-a6c6-9443d048cdb0",
                    UserName = "admin@test.com",
                    NormalizedUserName = "ADMIN@TEST.COM",
                    Email = "admin@test.com",
                    NormalizedEmail = "ADMIN@TEST.COM",
                    EmailConfirmed = true,
                    PasswordHash = hasher.HashPassword(null!, "Admin1!")
                },
                new ApplicationUser
                {
                    Id = "8e445865-a24d-4543-a6c6-9443d048cdb1",
                    UserName = "organizer@test.com",
                    NormalizedUserName = "ORGANIZER@TEST.COM",
                    Email = "organizer@test.com",
                    NormalizedEmail = "ORGANIZER@TEST.COM",
                    EmailConfirmed = true,
                    PasswordHash = hasher.HashPassword(null!, "Organizer1!")
                },
                new ApplicationUser
                {
                    Id = "8e445865-a24d-4543-a6c6-9443d048cdb2",
                    UserName = "user@test.com",
                    NormalizedUserName = "USER@TEST.COM",
                    Email = "user@test.com",
                    NormalizedEmail = "USER@TEST.COM",
                    EmailConfirmed = true,
                    PasswordHash = hasher.HashPassword(null!, "User1!")
                });

            // asocierea utilizator – rol
            context.UserRoles.AddRange(
                new IdentityUserRole<string> { RoleId = "2c5e174e-3b0e-446f-86af-483d56fd7210", UserId = "8e445865-a24d-4543-a6c6-9443d048cdb0" },
                new IdentityUserRole<string> { RoleId = "2c5e174e-3b0e-446f-86af-483d56fd7211", UserId = "8e445865-a24d-4543-a6c6-9443d048cdb1" },
                new IdentityUserRole<string> { RoleId = "2c5e174e-3b0e-446f-86af-483d56fd7212", UserId = "8e445865-a24d-4543-a6c6-9443d048cdb2" });

            context.SaveChanges();
        }
    }
}
// #endregion
