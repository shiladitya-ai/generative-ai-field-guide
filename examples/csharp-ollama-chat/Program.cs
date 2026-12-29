// Minimal C#/.NET console example: chat with a local model via Ollama.
//
// Concept taught: local inference from .NET (docs/04-inference-and-serving.md).
// No NuGet dependencies — HttpClient + System.Text.Json from the BCL only.
// .NET 8 or later.
//
// Run (from this folder):
//   dotnet new console -n CsharpOllamaChat -o . --force   (once, if no .csproj)
//   dotnet run -- "What is a KV cache?"
// Environment:
//   OLLAMA_HOST   default http://localhost:11434
//   OLLAMA_MODEL  default qwen3:4b

using System.Net.Http.Json;
using System.Text.Json;
using System.Text.Json.Serialization;

var host = Environment.GetEnvironmentVariable("OLLAMA_HOST")
           ?? "http://localhost:11434";
var model = Environment.GetEnvironmentVariable("OLLAMA_MODEL") ?? "qwen3:4b";
var prompt = args.Length > 0
    ? string.Join(' ', args)
    : "In two sentences, what is a KV cache?";

using var http = new HttpClient { BaseAddress = new Uri(host) };
http.Timeout = TimeSpan.FromMinutes(5); // first load + slow tokens on small GPUs

var request = new ChatRequest(
    Model: model,
    Messages:
    [
        new ChatMessage("system", "You are a concise technical assistant."),
        new ChatMessage("user", prompt),
    ],
    Stream: false,
    Options: new ChatOptions(Temperature: 0.2, NumCtx: 16384));

Console.WriteLine($"[{model} @ {host}] {prompt}\n");

try
{
    using var response = await http.PostAsJsonAsync("/api/chat", request);
    response.EnsureSuccessStatusCode();

    var result = await response.Content.ReadFromJsonAsync<ChatResponse>()
        ?? throw new InvalidOperationException("Empty response from Ollama.");

    Console.WriteLine(result.Message?.Content?.Trim());

    // Ollama reports timings in nanoseconds; turn them into the two numbers
    // that matter: time-to-first-token (prefill) and decode tokens/second.
    if (result is { PromptEvalDuration: > 0, EvalCount: > 0, EvalDuration: > 0 })
    {
        var ttftMs = result.PromptEvalDuration / 1_000_000.0;
        var tokPerSec = result.EvalCount / (result.EvalDuration / 1_000_000_000.0);
        Console.WriteLine(
            $"\n[prompt {result.PromptEvalCount} tok, prefill {ttftMs:F0} ms, " +
            $"generated {result.EvalCount} tok at {tokPerSec:F1} tok/s]");
    }
}
catch (HttpRequestException ex)
{
    Console.Error.WriteLine($"Could not reach Ollama at {host}: {ex.Message}");
    Console.Error.WriteLine("Is it running?  ollama serve   then:  ollama pull " + model);
    return 1;
}

return 0;

// --- Wire shapes (only the fields this example uses) -----------------------

record ChatRequest(
    [property: JsonPropertyName("model")] string Model,
    [property: JsonPropertyName("messages")] ChatMessage[] Messages,
    [property: JsonPropertyName("stream")] bool Stream,
    [property: JsonPropertyName("options")] ChatOptions Options);

record ChatMessage(
    [property: JsonPropertyName("role")] string Role,
    [property: JsonPropertyName("content")] string Content);

record ChatOptions(
    [property: JsonPropertyName("temperature")] double Temperature,
    [property: JsonPropertyName("num_ctx")] int NumCtx);

record ChatResponse(
    [property: JsonPropertyName("message")] ChatMessage? Message,
    [property: JsonPropertyName("prompt_eval_count")] int PromptEvalCount,
    [property: JsonPropertyName("prompt_eval_duration")] long PromptEvalDuration,
    [property: JsonPropertyName("eval_count")] int EvalCount,
    [property: JsonPropertyName("eval_duration")] long EvalDuration);
