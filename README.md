# Python AI Tutor Assignment

## Aim
To demonstrate how a Python program can send prompts to a Large Language Model (LLM) using Groq, make independent requests, maintain a multi-turn conversation, and call the API directly.

## Programs included
1. `1_groq_demo.py` — sends one prompt and prints the answer.
2. `2_groq_message_response.py` — makes two independent requests with the same tutor instruction.
3. `3_groq_chat.py` — uses one Conversation object so the follow-up can use the earlier chat context.
4. `request_api.py` — calls the Groq Chat Completions API using `requests`.
5. `ollama_windows_guide.md` — optional local-model procedure for Windows.

## Requirements
- Windows 10/11 or another Python-supported operating system
- Python 3.10 or newer recommended
- Internet connection for Groq API examples
- A Groq API key for the Groq examples
- Ollama is optional and is not required for the Groq programs

## Setup on Windows PowerShell
Open PowerShell in this project folder and run:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run this for the current PowerShell window only, then activate again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

## Configure Groq
1. Sign in to the Groq developer console and create an API key if your account allows it.
2. Keep the key private. Do not paste it into source code, screenshots, GitHub, or messages.
3. In the same PowerShell window, set the environment variable:

```powershell
$env:GROQ_API_KEY="your_actual_key"
```

The `llm-groq` plugin may also require its own model configuration depending on the installed version. Check the plugin's setup instructions if `llm.get_model(...)` reports that the model is not configured.

## Run the programs
Run one at a time:

```powershell
python 1_groq_demo.py
python 2_groq_message_response.py
python 3_groq_chat.py
python request_api.py
```

The Groq model name shown in the supplied assignment screenshots is retained in the first three scripts. For `request_api.py`, the model ID is also retained from the screenshot. If Groq reports that a model is unavailable, select a model currently listed in your Groq console and replace the model ID in the relevant script.

## Concepts demonstrated
- **Prompt:** the question or instruction sent to the model.
- **System instruction:** sets the assistant's role and response style.
- **Independent calls:** each prompt is a separate request; the second request is not automatically given the first request's conversation history.
- **Multi-turn conversation:** the Conversation object keeps earlier user and assistant turns for follow-up questions.
- **REST API:** Python sends an HTTP POST request containing a JSON payload and receives a JSON response.

## Expected result
The programs should print an AI-generated answer in the terminal. Exact wording can vary between runs because the model generates responses dynamically. Example outputs are provided in `sample_results.md`; they are examples, not captured live API responses.

## Common errors
- `GROQ_API_KEY is not set`: set the environment variable in the same terminal.
- `401 Unauthorized`: check that the key is valid and active; never share it.
- `404` or model-not-found: check the model ID in the Groq console.
- `429`: the service may have a rate or usage limit; wait and retry later.
- `ModuleNotFoundError`: activate `.venv` and install `requirements.txt`.
- Network timeout: check your internet connection and retry.
