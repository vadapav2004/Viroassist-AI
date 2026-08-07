from app.pipeline.retrieval import retrieve
from app.reasoning.prompt_builder import build_prompt
from app.llm.service import LLMService


class ClinicalReasoningEngine:
    """
    Coordinates retrieval, prompt construction,
    and LLM generation.
    """

    def __init__(self):
        self.llm = LLMService()

    def answer(self, question: str, top_k: int = 3) -> str:
        # Retrieve relevant clinical context
        results = retrieve(question, top_k=top_k)

        # Extract retrieved documents
        documents = results.get("documents", [[]])[0]

        # Build structured prompt
        prompt = build_prompt(
            question=question,
            retrieved_chunks=documents,
        )

        # Generate response using Gemini
        response = self.llm.generate(prompt)

        return response
