import llm

# Connect to the Groq model configured through the llm-groq plugin.
model = llm.get_model("groq/openai/gpt-oss-120b")

response = model.prompt("Explain artificial intelligence in simple words.")
print(response.text())
