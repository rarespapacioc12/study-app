var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllersWithViews();

var app = builder.Build();

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseRouting();
app.UseAuthorization();
app.MapStaticAssets();

// #region rute
// folosite de RedirectToRoute; înaintea rutei default
app.MapControllerRoute(
    name: "students_index",
    pattern: "students/index",
    defaults: new { controller = "Students", action = "Index" });

app.MapControllerRoute(
    name: "students_show",
    pattern: "students/show/{id}",
    defaults: new { controller = "Students", action = "Show" });
// #endregion

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

app.Run();
