using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using System.Text.Json.Serialization;

namespace EventHub.Services;

// #region serviciu
// aceeași interfață, alt furnizor: restul aplicației nu se modifică
public class GoogleSentimentAnalysisService : ISentimentAnalysisService
{
    private readonly HttpClient _httpClient;
    private readonly string _apiKey;
    private readonly ILogger<GoogleSentimentAnalysisService> _logger;

    private const string BaseUrl = "https://generativelanguage.googleapis.com/v1beta/models/";
    private const string ModelName = "gemini-3.5-flash-lite";

    public GoogleSentimentAnalysisService(HttpClient httpClient, IConfiguration configuration, ILogger<GoogleSentimentAnalysisService> logger)
    {
        _httpClient = httpClient;
        _apiKey = configuration["GoogleAI:ApiKey"] ?? string.Empty;
        _logger = logger;

        // cheia se trimite într-un antet, nu în URL
        _httpClient.DefaultRequestHeaders.Add("x-goog-api-key", _apiKey);
        _httpClient.DefaultRequestHeaders.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));
        _httpClient.Timeout = TimeSpan.FromSeconds(20);
    }

    public async Task<SentimentResult> AnalyzeSentimentAsync(string text)
    {
        if (string.IsNullOrWhiteSpace(_apiKey))
        {
            _logger.LogWarning("GoogleAI:ApiKey nu este configurat în appsettings.json");
            return new SentimentResult { Success = false, ErrorMessage = "Cheia API nu este configurată" };
        }
        try
        {
            var prompt = $@"You are a sentiment analysis assistant. Analyze the sentiment of the given text and respond ONLY with a JSON object in this exact format:
{{""label"": ""positive|neutral|negative"", ""confidence"": 0.0-1.0}}
Rules:
- label must be exactly one of: positive, neutral, negative
- confidence must be a number between 0.0 and 1.0
- Do not include any other text, only the JSON object
Analyze the sentiment of this review: ""{text}""";

            // structura cererii este alta decât la OpenAI: contents și parts
            var requestBody = new GoogleAiRequest
            {
                Contents = new List<GoogleAiContent>
                {
                    new GoogleAiContent { Parts = new List<GoogleAiPart> { new GoogleAiPart { Text = prompt } } }
                },
                GenerationConfig = new GoogleAiGenerationConfig { ResponseMimeType = "application/json", MaxOutputTokens = 1024 }
            };
            var content = new StringContent(JsonSerializer.Serialize(requestBody), Encoding.UTF8, "application/json");

            var response = await _httpClient.PostAsync($"{BaseUrl}{ModelName}:generateContent", content);
            var responseContent = await response.Content.ReadAsStringAsync();
            if (!response.IsSuccessStatusCode)
            {
                _logger.LogError("Eroare Google AI API: {StatusCode} - {Content}", response.StatusCode, responseContent);
                return new SentimentResult { Success = false, ErrorMessage = $"Eroare API: {response.StatusCode}" };
            }

            // candidates[0].content.parts[0].text
            var googleResponse = JsonSerializer.Deserialize<GoogleAiResponse>(responseContent);
            var assistantMessage = googleResponse?.Candidates?.FirstOrDefault()?.Content?.Parts?.FirstOrDefault()?.Text;
            if (string.IsNullOrEmpty(assistantMessage))
            {
                return new SentimentResult { Success = false, ErrorMessage = "Răspuns gol de la API" };
            }

            var sentimentData = JsonSerializer.Deserialize<SentimentResponse>(CleanJsonResponse(assistantMessage));
            if (sentimentData == null)
            {
                return new SentimentResult { Success = false, ErrorMessage = "Nu s-a putut parsa răspunsul sentiment" };
            }
            var label = sentimentData.Label?.ToLower() switch
            {
                "positive" => "positive",
                "negative" => "negative",
                _ => "neutral"
            };
            return new SentimentResult { Label = label, Confidence = Math.Clamp(sentimentData.Confidence, 0.0, 1.0), Success = true };
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Eroare la analiza sentimentului");
            return new SentimentResult { Success = false, ErrorMessage = ex.Message };
        }
    }

    // modelul poate pune răspunsul între ```json și ```
    private static string CleanJsonResponse(string response)
    {
        var cleaned = response.Trim();
        if (cleaned.StartsWith("```json"))
        {
            cleaned = cleaned.Substring(7);
        }
        else if (cleaned.StartsWith("```"))
        {
            cleaned = cleaned.Substring(3);
        }
        if (cleaned.EndsWith("```"))
        {
            cleaned = cleaned.Substring(0, cleaned.Length - 3);
        }
        return cleaned.Trim();
    }
}
// #endregion

// #region clase
public class GoogleAiRequest
{
    [JsonPropertyName("contents")]
    public List<GoogleAiContent>? Contents { get; set; }

    [JsonPropertyName("generationConfig")]
    public GoogleAiGenerationConfig? GenerationConfig { get; set; }
}

public class GoogleAiContent
{
    [JsonPropertyName("parts")]
    public List<GoogleAiPart>? Parts { get; set; }
}

public class GoogleAiPart
{
    [JsonPropertyName("text")]
    public string? Text { get; set; }
}

public class GoogleAiGenerationConfig
{
    [JsonPropertyName("responseMimeType")]
    public string? ResponseMimeType { get; set; }

    [JsonPropertyName("maxOutputTokens")]
    public int MaxOutputTokens { get; set; }
}

public class GoogleAiResponse
{
    [JsonPropertyName("candidates")]
    public List<GoogleAiCandidate>? Candidates { get; set; }
}

public class GoogleAiCandidate
{
    [JsonPropertyName("content")]
    public GoogleAiContent? Content { get; set; }
}
// #endregion
