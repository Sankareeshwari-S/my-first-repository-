# Sample Final Results

These are illustrative examples of the kind of output expected. Actual answers and wording will vary when the programs are run.

## 1. Basic Groq response
**Prompt:** Explain artificial intelligence in simple words.

**Sample output:**
Artificial intelligence (AI) is technology that helps computers perform tasks that usually need human intelligence, such as understanding language or recognizing images. For example, a voice assistant can understand a spoken question and provide an answer.

## 2. Two independent requests
**Call 1 — Prompt:** What is a Python list?

**Sample output:**
A Python list is a collection that stores multiple items in one variable. Example: `fruits = ["apple", "mango", "orange"]`.

**Call 2 — Prompt:** What is a Python dictionary?

**Sample output:**
A Python dictionary stores information as key-value pairs. Example: `student = {"name": "Anu", "age": 20}`.

**Result:** Both requests use the same tutor instruction, but they are independent calls.

## 3. Multi-turn conversation
**Turn 1 — Prompt:** How do I loop through the given shopping-item list?

**Sample output:**
Use a `for` loop to visit each item in the list one by one. Example: `for item in items: print(item)`.

**Turn 2 — Prompt:** How do I print only items starting with 'm'?

**Sample output:**
Use a `for` loop with an `if` condition and `startswith("m")`. Example: `for item in items: if item.startswith("m"): print(item)`.

**Result:** The second prompt is sent through the same Conversation object, which retains the earlier chat context.

## 4. Direct Groq API request
**Expected terminal result:**
- An HTTP status code, normally `200` for a successful request.
- A JSON response containing the model's reply.
- The assistant answer printed separately.

The exact JSON and answer depend on the model response. A successful result cannot be claimed until the program is run with a valid API key and an available model.

## 5. Optional Ollama result
After installing Ollama and downloading a model, a prompt entered in the Ollama chat should produce a local model response. The model runs on the computer; the first model download requires internet access.
