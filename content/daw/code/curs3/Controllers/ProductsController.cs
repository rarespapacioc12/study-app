using Curs3.Models;
using Microsoft.AspNetCore.Mvc;

namespace Curs3.Controllers;

public class ProductsController : Controller
{
    // #region lista
    // simulăm baza de date utilizând o listă de produse
    private List<Product> products = new List<Product>
    {
        new Product { Id = 1, Name = "Produs1", Description = "Descriere produs 1", Price = 350 },
        new Product { Id = 2, Name = "Produs2", Description = "Descriere produs 2", Price = 550 },
        new Product { Id = 3, Name = "Produs3", Description = "Descriere produs 3", Price = 150 }
    };

    // Acțiunea care afișează lista de produse
    public IActionResult Index()
    {
        // Se transmite lista de produse către View-ul Index
        ViewBag.Products = products;
        return View();
    }
    // #endregion

    // #region adauga
    // Produsul adăugat există doar până la sfârșitul acestei cereri.
    public string Adauga()
    {
        products.Add(new Product { Id = 4, Name = "Produs4", Price = 99 });
        return "Produse în listă: " + products.Count;
    }

    public string Numar()
    {
        return "Produse în listă: " + products.Count;
    }
    // #endregion
}
