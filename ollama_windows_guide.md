# Optional: Run Ollama on Windows

This is an optional alternative to Groq. It runs a downloaded model locally and does not require a Groq API key.

## Requirements
The supplied guide recommends Windows 10/11, at least 8 GB RAM (16 GB or more recommended), and around 10 GB free disk space. Actual requirements vary by model.

## Steps
1. Visit the official download page: https://ollama.com/download
2. Download and install Ollama for Windows.
3. Open PowerShell and verify:

```powershell
ollama --version
```

4. Check that the local service responds:

```powershell
Invoke-RestMethod -Uri "http://localhost:11434"
```

5. Download and run the model used in the supplied guide:

```powershell
ollama run llama3.2
```

6. At the `>>>` prompt, enter a question, for example:

```text
Explain how an API works in 3 bullet points.
```

7. To leave the interactive chat, type:

```text
/bye
```

## One prompt from PowerShell

```powershell
ollama run llama3.2 "Write a short Python function to check if a number is prime."
```

## Optional REST API test

```powershell
$body = @{
    model = "llama3.2"
    messages = @(
        @{
            role = "user"
            content = "Give me two tips for writing clean code."
        }
    )
    stream = $false
} | ConvertTo-Json -Depth 3

$response = Invoke-RestMethod -Uri "http://localhost:11434/api/chat" `
    -Method Post -Body $body -ContentType "application/json"

$response.message.content
```
