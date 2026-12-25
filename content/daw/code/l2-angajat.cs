namespace Laborator2;

// #region solutie
public class Employee
{
    public int EmployeeId { get; set; }
    public string FirstName { get; set; }
    public string LastName { get; set; }
    public decimal Salary { get; set; }

    public Employee(int employeeId, string firstName, string lastName, decimal salary)
    {
        this.EmployeeId = employeeId; // cu this
        this.FirstName = firstName;
        LastName = lastName;          // fără this: același efect
        Salary = salary;
    }

    public void Index()
    {
        Console.WriteLine("Employee ID: " + EmployeeId);
        Console.WriteLine("First Name: " + FirstName);
        Console.WriteLine("Last Name: " + LastName);
        Console.WriteLine("Salary: " + Salary);
    }
}

class Program
{
    static void Main(string[] args)
    {
        // ordinea argumentelor: id, prenume, nume, salariu
        Employee emp = new Employee(1, "Lucian", "Popescu", 2500);
        emp.Index();
    }
}
// #endregion
