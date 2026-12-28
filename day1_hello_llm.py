from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain RAG in two sentences for a Java backend engineer.",
)

print(interaction.output_text)
print(interaction.usage)
