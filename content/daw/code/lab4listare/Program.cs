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

// #region ruteshow
// înaintea rutei default
app.MapControllerRoute(
    name: "EventsShow",
    pattern: "evenimente/show/{id?}",
    defaults: new { controller = "Events", action = "Show" });
// #endregion

// #region rutedefault
app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Events}/{action=listare}/{id?}")
    .WithStaticAssets();
// #endregion

app.Run();
