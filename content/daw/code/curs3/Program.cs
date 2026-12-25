var builder = WebApplication.CreateBuilder(args);

// serviciile pentru Controller-e și View-uri
builder.Services.AddControllersWithViews();

var app = builder.Build();

// pipeline-ul middleware
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseRouting();
app.UseAuthorization();
app.MapStaticAssets();   // servește fișierele din wwwroot

// #region users
app.MapControllerRoute(
    name: "Users",
    pattern: "users/{controller=Students}/{action=Index}/{name=world!!!}");
// #endregion

// #region users2
app.MapControllerRoute(
    name: "Users2",
    pattern: "users/{name?}/{id?}",
    defaults: new { controller = "Students", action = "Index" });
// #endregion

// #region homepage
app.MapControllerRoute(
    name: "HomePage",
    pattern: "Home/Page/{controller=Home}/{action=Index}");
// #endregion

// #region verify
app.MapControllerRoute(
    name: "Verify",
    pattern: "Verify/{id:range(10,100)}",
    defaults: new { controller = "Home", action = "Verify" });
// #endregion

// #region verifydigits
app.MapControllerRoute(
    name: "VerifyDigits",
    pattern: "VerifyDigits/{id:regex(^\\d+$)}",
    defaults: new { controller = "Home", action = "VerifyDigits" });
// #endregion

// #region helloeveryone
// înaintea rutei default
app.MapControllerRoute(
    name: "HelloEveryone",
    pattern: "{controller=Students}/{action=Index}/{name=Everyone}/{id?}")
    .WithStaticAssets();
// #endregion

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

app.Run();
