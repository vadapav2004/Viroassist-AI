def build_prompt(question: str, retrieved_chunks: list[str]) -> str:
    """
    Build a structured prompt for the LLM.
    """

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are ViroAssist, an AI clinical decision support assistant.

Use ONLY the retrieved medical information below.

If the answer cannot be found, clearly say that the uploaded document does not contain enough information.

Retrieved Context:
------------------

{context}

------------------

Doctor's Question:
{question}

Respond using this exact structure.

Summary

Evidence

Possible Interpretation

Recommended Next Steps

Limitations
"""

    return prompt.strip()
