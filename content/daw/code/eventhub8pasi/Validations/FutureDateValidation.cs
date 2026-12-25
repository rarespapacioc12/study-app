// #region clasa
using System.ComponentModel.DataAnnotations;

namespace EventHub.Validations;

// atribut personalizat: data evenimentului trebuie să fie în viitor
public class FutureDateValidation : ValidationAttribute
{
    protected override ValidationResult? IsValid(object? value, ValidationContext validationContext)
    {
        // lipsa valorii este verificată de [Required]
        if (value is null)
        {
            return ValidationResult.Success;
        }
        if (value is DateTime date && date > DateTime.Now)
        {
            return ValidationResult.Success;
        }
        return new ValidationResult("Data evenimentului trebuie să fie în viitor");
    }
}
// #endregion
