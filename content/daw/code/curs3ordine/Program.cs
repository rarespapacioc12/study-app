var builder = WebApplication.CreateBuilder(args);
builder.Services.AddControllersWithViews();
var app = builder.Build();

app.UseRouting();
app.UseAuthorization();
app.MapStaticAssets();

// #region rute
// ordinea greșită: ruta default prima
app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

app.MapControllerRoute(
    name: "HelloEveryone",
    pattern: "{controller=Students}/{action=Index}/{name=Everyone}/{id?}")
    .WithStaticAssets();
// #endregion

app.Run();
