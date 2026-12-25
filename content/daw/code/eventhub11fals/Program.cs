using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using EventHub.Data;
using EventHub.Models;
using EventHub.Services;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
var connectionString = builder.Configuration.GetConnectionString("DefaultConnection") ?? throw new InvalidOperationException("Connection string 'DefaultConnection' not found.");
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(connectionString));
builder.Services.AddDatabaseDeveloperPageExceptionFilter();

// #region identity
// PASUL 2: ApplicationUser și serviciile pentru roluri
builder.Services.AddDefaultIdentity<ApplicationUser>(options => options.SignIn.RequireConfirmedAccount = true)
    .AddRoles<IdentityRole>()
    .AddEntityFrameworkStores<ApplicationDbContext>();
// #endregion


// #region antiforgery
// tokenul antiforgery se verifică la toate cererile POST, PUT, PATCH și DELETE
builder.Services.AddControllersWithViews(options =>
    options.Filters.Add(new AutoValidateAntiforgeryTokenAttribute()));
// #endregion

// #region sentiment
// furnizorul este acum Google; se schimbă doar clasa de aici
// handler-ul fals răspunde în locul rețelei: util la testare, se scoate în aplicația reală
builder.Configuration["GoogleAI:ApiKey"] = "cheie-falsa";
builder.Services.AddHttpClient<ISentimentAnalysisService, GoogleSentimentAnalysisService>()
    .ConfigurePrimaryHttpMessageHandler(() => new RaspunsFals());
// #endregion

var app = builder.Build();

// #region seed
// PASUL 5: rolurile și utilizatorii inițiali
using (var scope = app.Services.CreateScope())
{
    var services = scope.ServiceProvider;
    SeedData.Initialize(services);
}
// #endregion

// Configure the HTTP request pipeline.
if (app.Environment.IsDevelopment())
{
    app.UseMigrationsEndPoint();
}
else
{
    app.UseExceptionHandler("/Home/Error");
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}

app.UseHttpsRedirection();

// #region statice
// servește și fișierele adăugate în wwwroot după pornire (imaginile încărcate)
app.UseStaticFiles();
// #endregion

app.UseRouting();

app.UseAuthorization();

app.MapStaticAssets();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

app.MapRazorPages()
   .WithStaticAssets();

app.Run();
