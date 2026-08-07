import json

from app.pipeline.retrieval import retrieve
from app.reasoning.prompt_builder import build_prompt
from app.reasoning.response_formatter import format_response
from app.llm.service import LLMService


class ClinicalReasoningEngine:
    """
    Coordinates retrieval, prompt construction,
    LLM generation, and response formatting.
    """

    def __init__(self):
        self.llm = LLMService()

    def answer(self, question: str, top_k: int = 3):
        # 1. Retrieve relevant clinical context
        results = retrieve(question, top_k=top_k)

        # 2. Extract retrieved documents
        documents = results.get("documents", [[]])[0]

        # 3. Build prompt
        prompt = build_prompt(
            question=question,
            retrieved_chunks=documents,
        )

        # 4. Ask Gemini
        raw_response = self.llm.generate(prompt)

        # 5. Parse Gemini JSON response
        data = json.loads(raw_response)

        # 6. Validate and format response
        return format_response(
            summary=data["summary"],
            evidence=data["evidence"],
            possible_interpretation=data["possible_interpretation"],
            recommended_next_steps=data["recommended_next_steps"],
            limitations=data["limitations"],
        )
