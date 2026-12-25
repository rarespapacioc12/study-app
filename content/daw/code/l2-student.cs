namespace Laborator2;

// #region solutie
class Program
{
    static void Main(string[] args)
    {
        Student student = new Student("Ana", 2);
        Console.WriteLine(student.Describe());
    }
}

// parametrii constructorului primar stau după numele clasei
public class Student(string name, int year)
{
    public string Name { get; } = name;
    public int Year { get; } = year;

    public string Describe()
    {
        return $"{Name}, anul {Year}";
    }
}
// #endregion
