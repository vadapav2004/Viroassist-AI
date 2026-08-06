# Judges FAQ

Version: 1.0

---

# 1. What problem does ViroAssist solve?

Healthcare professionals often review multiple reports, laboratory values, clinical notes, and medical guidelines under significant time pressure. ViroAssist reduces this cognitive load by extracting clinically relevant information, retrieving evidence from trusted medical sources, and presenting transparent clinical reasoning to support decision-making.

---

# 2. Is ViroAssist replacing doctors?

No.

ViroAssist is designed as a Clinical Decision Support System (CDSS), not an autonomous diagnostic system.

The platform assists healthcare professionals by organizing information, retrieving evidence, and explaining clinical reasoning. Final diagnosis and treatment decisions always remain with qualified clinicians.

---

# 3. What makes ViroAssist different from ChatGPT?

ChatGPT is a general-purpose conversational model.

ViroAssist is a structured clinical reasoning system.

Key differences include:

- Medical document intelligence
- Clinical entity extraction
- Retrieval-Augmented Generation (RAG)
- Transparent Clinical Reasoning Engine (TCRE)
- Differential diagnosis support
- Evidence matrix
- Guideline matching
- Missing evidence detection
- Structured clinical reports

Rather than simply answering questions, ViroAssist exposes the reasoning behind every recommendation.

---

# 4. Why didn't you train your own AI model?

Training a medical language model requires massive datasets, specialized compute resources, extensive validation, and regulatory considerations.

Instead, ViroAssist builds on a strong foundation language model and augments it with Retrieval-Augmented Generation (RAG), allowing responses to remain grounded in trusted medical evidence while avoiding the cost and complexity of training from scratch.

---

# 5. What AI model are you using?

The system is provider-independent.

The primary provider is Google Gemini.

The architecture also supports Groq-hosted models and local Ollama deployments through a common abstraction layer.

This design allows the application to switch providers without changing business logic.

---

# 6. Why use RAG?

Medical knowledge evolves continuously.

Retraining a language model every time clinical guidelines change is impractical.

RAG enables the system to retrieve current medical guidance at inference time, reducing hallucinations and improving transparency.

---

# 7. How do you reduce hallucinations?

Multiple strategies are used:

- Retrieval-Augmented Generation
- Trusted medical knowledge sources
- Structured prompting
- Clinical entity extraction
- Evidence validation
- Guideline citations
- Transparent reasoning

The system is designed to explain how conclusions were reached rather than presenting unsupported answers.

---

# 8. Why viral diseases?

The hackathon focuses on building a high-quality proof of concept.

Restricting the scope to viral diseases allows us to develop deeper clinical workflows and stronger reasoning while keeping the architecture reusable for future specialties.

---

# 9. Can this support other medical specialties?

Yes.

The core reasoning engine is domain-independent.

Future modules such as oncology, cardiology, pulmonology, and neurology can reuse the same architecture while replacing only the specialty-specific knowledge base.

---

# 10. What happens when information is missing?

The system explicitly identifies missing clinical evidence.

Rather than making unsupported assumptions, ViroAssist recommends additional investigations or information that would improve diagnostic confidence.

---

# 11. How does the system ensure transparency?

Every report includes:

- Supporting findings
- Contradicting findings
- Missing information
- Differential diagnoses
- Guideline references
- Recommended investigations

This allows clinicians to understand the reasoning process rather than relying on a black-box output.

---

# 12. What technologies power ViroAssist?

Frontend

- React
- TypeScript
- Tailwind CSS

Backend

- FastAPI
- Python

AI

- Google Gemini
- Retrieval-Augmented Generation
- ChromaDB
- Hugging Face Embeddings

Infrastructure

- Docker
- GitHub

---

# 13. Is patient data stored permanently?

In the hackathon version, uploaded reports are processed only for the active analysis session.

Future production deployments would include secure storage, encryption, audit logging, and configurable data retention policies aligned with applicable healthcare regulations.

---

# 14. What are the current limitations?

Current limitations include:

- Viral diseases only
- Prototype-quality validation
- Dependence on document quality
- Internet connectivity for hosted LLM providers
- Not intended for autonomous diagnosis

These limitations are acknowledged by design and define the current project scope.

---

# 15. How would you evaluate the system?

Potential evaluation metrics include:

- Clinical relevance
- Evidence retrieval quality
- Response latency
- Hallucination rate
- Citation accuracy
- User satisfaction from clinicians
- End-to-end workflow efficiency

Clinical validation would require collaboration with healthcare professionals.

---

# 16. What is the long-term vision?

ViroAssist is the first domain-specific implementation of a broader AI platform.

The long-term goal is to build a reusable clinical reasoning engine capable of supporting multiple medical specialties through modular knowledge bases and explainable AI workflows.

---

# Closing Statement

ViroAssist is not designed to replace clinical expertise.

Its purpose is to reduce information overload, improve transparency, and support healthcare professionals with evidence-based, explainable clinical reasoning.
