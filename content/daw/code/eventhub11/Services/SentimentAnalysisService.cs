using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;

namespace EventHub.Services;

// #region contract
// rezultatul întors de serviciu către aplicație
public class SentimentResult
{
    public string Label { get; set; } = "neutral"; // positive, neutral, negative
    public double Confidence { get; set; } = 0.0;  // 0.0 - 1.0
    public bool Success { get; set; } = false;
    public string? ErrorMessage { get; set; }
}

// Controller-ele depind de interfață, nu de o implementare anume
public interface ISentimentAnalysisService
{
    Task<SentimentResult> AnalyzeSentimentAsync(string text);
}
// #endregion

public class SentimentAnalysisService : ISentimentAnalysisService
{
    // #region constructor
    private readonly HttpClient _httpClient;
    private readonly string _apiKey;
    private readonly ILogger<SentimentAnalysisService> _logger;

    private const string ModelName = "gpt-6-luna";

    // HttpClient este creat de IHttpClientFactory (AddHttpClient în Program.cs)
    public SentimentAnalysisService(HttpClient httpClient, IConfiguration configuration, ILogger<SentimentAnalysisService> logger)
    {
        _httpClient = httpClient;
        _apiKey = configuration["OpenAI:ApiKey"] ?? string.Empty;
        _logger = logger;

        _httpClient.BaseAddress = new Uri("https://api.openai.com/v1/");
        _httpClient.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", _apiKey);
        _httpClient.DefaultRequestHeaders.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));
        _httpClient.Timeout = TimeSpan.FromSeconds(20); // implicit ar aștepta 100 de secunde
    }
    // #endregion

    // #region analiza
    public async Task<SentimentResult> AnalyzeSentimentAsync(string text)
    {
        if (string.IsNullOrWhiteSpace(_apiKey))
        {
            _logger.LogWarning("OpenAI:ApiKey nu este configurat în appsettings.json");
            return new SentimentResult { Success = false, ErrorMessage = "Cheia API nu este configurată" };
        }

        try
        {
            var systemPrompt = @"You are a sentiment analysis assistant. Analyze the sentiment of the given text and respond ONLY with a JSON object in this exact format:
{""label"": ""positive|neutral|negative"", ""confidence"": 0.0-1.0}
Rules:
- label must be exactly one of: positive, neutral, negative
- confidence must be a number between 0.0 and 1.0
- Do not include any other text, only the JSON object";
            var userPrompt = $"Analyze the sentiment of this review: \"{text}\"";

            // cererea pentru endpoint-ul Chat Completions
            var requestBody = new
            {
                model = ModelName,
                messages = new[]
                {
                    new { role = "system", content = systemPrompt },
                    new { role = "user", content = userPrompt }
                },
                reasoning_effort = "none",
                max_completion_tokens = 50,
                response_format = new { type = "json_object" }
            };
            var content = new StringContent(JsonSerializer.Serialize(requestBody), Encoding.UTF8, "application/json");

            var response = await _httpClient.PostAsync("chat/completions", content);
            var responseContent = await response.Content.ReadAsStringAsync();
            if (!response.IsSuccessStatusCode)
            {
                _logger.LogError("Eroare OpenAI API: {StatusCode} - {Content}", response.StatusCode, responseContent);
                return new SentimentResult { Success = false, ErrorMessage = $"Eroare API: {response.StatusCode}" };
            }

            // choices[0].message.content conține, ca text, JSON-ul mic cu sentimentul
            var openAiResponse = JsonSerializer.Deserialize<OpenAiResponse>(responseContent);
            var assistantMessage = openAiResponse?.Choices?.FirstOrDefault()?.Message?.Content;
            if (string.IsNullOrEmpty(assistantMessage))
            {
                return new SentimentResult { Success = false, ErrorMessage = "Răspuns gol de la API" };
            }

            var sentimentData = JsonSerializer.Deserialize<SentimentResponse>(assistantMessage);
            if (sentimentData == null)
            {
                return new SentimentResult { Success = false, ErrorMessage = "Nu s-a putut parsa răspunsul sentiment" };
            }

            // răspunsul se validează: orice altă etichetă devine neutral, scorul rămâne între 0 și 1
            var label = sentimentData.Label?.ToLower() switch
            {
                "positive" => "positive",
                "negative" => "negative",
                _ => "neutral"
            };
            var confidence = Math.Clamp(sentimentData.Confidence, 0.0, 1.0);
            return new SentimentResult { Label = label, Confidence = confidence, Success = true };
        }
        catch (Exception ex)
        {
            // eroare de rețea, timeout, răspuns care nu este JSON
            _logger.LogError(ex, "Eroare la analiza sentimentului");
            return new SentimentResult { Success = false, ErrorMessage = ex.Message };
        }
    }
    // #endregion
}

// #region raspuns
// din răspunsul mare se citește doar choices[0].message.content
public class OpenAiResponse
{
    [JsonPropertyName("choices")]
    public List<Choice>? Choices { get; set; }
}

public class Choice
{
    [JsonPropertyName("message")]
    public Message? Message { get; set; }
}

public class Message
{
    [JsonPropertyName("content")]
    public string? Content { get; set; }
}

// JSON-ul mic, scris de model: {"label": "...", "confidence": ...}
public class SentimentResponse
{
    [JsonPropertyName("label")]
    public string? Label { get; set; }

    [JsonPropertyName("confidence")]
    public double Confidence { get; set; }
}
// #endregion
