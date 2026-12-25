using System.Net;
using System.Text.Json;

namespace EventHub.Services;

// #region handler
// ține locul serviciului Google: nicio cerere nu iese din aplicație
public class RaspunsFals : HttpMessageHandler
{
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
    {
        var cerere = JsonDocument.Parse(await request.Content!.ReadAsStringAsync(cancellationToken));
        var prompt = cerere.RootElement.GetProperty("contents")[0].GetProperty("parts")[0].GetProperty("text").GetString()!;
        if (prompt.Contains("limită"))
        {
            return new HttpResponseMessage(HttpStatusCode.TooManyRequests) { Content = new StringContent("{}") };
        }
        // JSON-ul mic, ca text, în JSON-ul mare
        var text = prompt.Contains("excelent") ? "```json\n{\"label\": \"Positive\", \"confidence\": 0.94}\n```"
                 : prompt.Contains("dezamăgitor") ? "{\"label\": \"negative\", \"confidence\": 0.89}"
                 : prompt.Contains("ciudat") ? "Îmi pare rău, nu pot răspunde."
                 : "{\"label\": \"altceva\", \"confidence\": 7}";
        var raspuns = new { candidates = new[] { new { content = new { parts = new[] { new { text } } } } } };
        return new HttpResponseMessage(HttpStatusCode.OK) { Content = new StringContent(JsonSerializer.Serialize(raspuns)) };
    }
}
// #endregion
