namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        Organizer organizer = new Organizer { Name = "Ana", Company = "FMI" };
        Console.WriteLine(organizer.Describe());

        Person person = organizer; // un Organizer este și o Person
        Console.WriteLine(person.Describe());
    }
}

public class Person
{
    public string Name { get; set; } = string.Empty;

    public virtual string Describe()
    {
        return $"Persoana: {Name}";
    }
}

public class Organizer : Person
{
    public string Company { get; set; } = string.Empty;

    public override string Describe()
    {
        return base.Describe() + $", organizator la {Company}";
    }
}
// #endregion
