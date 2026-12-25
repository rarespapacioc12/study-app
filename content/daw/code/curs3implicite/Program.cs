var builder = WebApplication.CreateBuilder(args);
builder.Services.AddControllersWithViews();
var app = builder.Build();

app.UseRouting();
app.UseAuthorization();
app.MapStaticAssets();

// #region rute
// fără valori implicite și fără id
app.MapControllerRoute(
    name: "default",
    pattern: "{controller}/{action}");
// #endregion

app.Run();
