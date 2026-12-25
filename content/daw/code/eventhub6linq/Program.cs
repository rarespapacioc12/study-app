using System.Text.Json.Serialization;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using EventHub.Data;

var builder = WebApplication.CreateBuilder(args);

// #region identity
// stringul de conexiune din appsettings.json
var connectionString = builder.Configuration.GetConnectionString("DefaultConnection")
    ?? throw new InvalidOperationException("Connection string 'DefaultConnection' not found.");

// contextul care conține și tabelele Identity
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(connectionString));

// serviciile pentru utilizatori; contul trebuie confirmat înainte de autentificare
builder.Services.AddDefaultIdentity<IdentityUser>(options => options.SignIn.RequireConfirmedAccount = true)
    .AddEntityFrameworkStores<ApplicationDbContext>();
// #endregion

// #region json
// necesar doar pentru afișarea rezultatelor în format JSON
builder.Services.AddControllersWithViews()
    .AddJsonOptions(options =>
        options.JsonSerializerOptions.ReferenceHandler = ReferenceHandler.IgnoreCycles);
// #endregion

var app = builder.Build();

// #region pipeline
app.UseHttpsRedirection();
app.UseRouting();
app.UseAuthorization();
app.MapStaticAssets();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

// paginile Register, Login etc. sunt Razor Pages
app.MapRazorPages()
   .WithStaticAssets();
// #endregion

app.Run();
