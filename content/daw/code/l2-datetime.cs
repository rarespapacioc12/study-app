namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        DateTime now = DateTime.Now;
        DateTime eventDate = new DateTime(2026, 11, 14, 10, 0, 0);
        DateTime deadline = eventDate.AddDays(-7); // o dată nouă; eventDate nu se schimbă

        Console.WriteLine(eventDate.ToString("dd.MM.yyyy HH:mm"));
        Console.WriteLine(deadline.ToString("dd.MM.yyyy"));
        Console.WriteLine(eventDate > now ? "Evenimentul urmeaza" : "Evenimentul a avut loc");
    }
}
// #endregion
