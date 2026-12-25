var builder = WebApplication.CreateBuilder(args);

// serviciile pentru Controller-e și View-uri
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

// Rutele proprii se scriu înaintea rutei default.

// #region concatenare
app.MapControllerRoute(
    name: "Concatenare",
    pattern: "concatenare/{param1}/{param2}",
    defaults: new { controller = "Examples", action = "Concatenare" });
// #endregion

// #region produs
app.MapControllerRoute(
    name: "Produs",
    pattern: "produs/{param1:int}/{param2:int?}",
    defaults: new { controller = "Examples", action = "Produs" });
// #endregion

// #region operatie
app.MapControllerRoute(
    name: "Operație",
    pattern: "operatie/{param1?}/{param2?}/{op?}",
    defaults: new { controller = "Examples", action = "Operatie" });
// #endregion

// #region studentsindex
// Varianta 1: /Students/Index
app.MapControllerRoute(
    name: "StudentsIndex",
    pattern: "Students/Index",
    defaults: new { controller = "Students", action = "Index" });

// Varianta 2: /students/all
app.MapControllerRoute(
    name: "StudentsAll",
    pattern: "students/all",
    defaults: new { controller = "Students", action = "Index" });
// #endregion

// #region studentscerut
// "new" este un text fix, deci ruta stă înaintea celor cu {id?}
app.MapControllerRoute(
    name: "StudentCreate",
    pattern: "students/new",
    defaults: new { controller = "Students", action = "Create" });

app.MapControllerRoute(
    name: "StudentShow",
    pattern: "students/{id:int?}",
    defaults: new { controller = "Students", action = "Show" });

// Același pattern ca StudentShow: URL-ul /students/7 nu ajunge niciodată aici.
app.MapControllerRoute(
    name: "StudentEdit",
    pattern: "students/{id:int?}",
    defaults: new { controller = "Students", action = "Edit" });

app.MapControllerRoute(
    name: "StudentDelete",
    pattern: "students/{id:int?}",
    defaults: new { controller = "Students", action = "Delete" });
// #endregion

// #region studentsreparat
// Conflictul dispare dacă fiecare operație are URL-ul ei.
app.MapControllerRoute(
    name: "StudentEditFix",
    pattern: "students/{id:int}/edit",
    defaults: new { controller = "Students", action = "Edit" });

app.MapControllerRoute(
    name: "StudentDeleteFix",
    pattern: "students/{id:int}/delete",
    defaults: new { controller = "Students", action = "Delete" });
// #endregion

// #region search
// Varianta 1: acceptă doar un număr corect: 10 cifre, prima este 0
app.MapControllerRoute(
    name: "NrTelefon",
    pattern: "search/telefon/{telef:regex(^0[0-9]{{9}}$)?}",
    defaults: new { controller = "Search", action = "NumarTelefon" });

// Varianta 2: orice șir de cifre care începe cu 0; lungimea se verifică în Controller
app.MapControllerRoute(
    name: "NrTelefon2",
    pattern: "search/telefon/{telef:regex(^0[0-9]*$)?}",
    defaults: new { controller = "Search", action = "NumarTelefon" });
// #endregion

// #region rutadefault
app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();
// #endregion

app.Run();
