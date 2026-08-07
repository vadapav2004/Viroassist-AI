from app.llm.service import LLMService

llm = LLMService()

response = llm.generate(
    "Reply with exactly: Hello from Gemini!"
)

print(response)
