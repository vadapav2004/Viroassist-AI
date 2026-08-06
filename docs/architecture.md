# System Architecture

# ViroAssist

Version: 1.0

Status: Draft

---

# Overview

ViroAssist is an AI-powered Clinical Decision Support System (CDSS) designed to assist healthcare professionals in evaluating viral disease cases through transparent clinical reasoning.

The platform combines document intelligence, Retrieval-Augmented Generation (RAG), structured clinical reasoning, and explainable AI into a modular architecture.

Rather than functioning as a conversational chatbot, ViroAssist follows a structured reasoning pipeline that mirrors a clinician's workflow.

---

# Architecture Principles

The system is designed around the following principles:

- Modular Design
- Explainable AI
- Evidence-First Reasoning
- Separation of Concerns
- Scalability
- Provider Independence
- Maintainability
- Security by Design

---

# High-Level Architecture

```                        Doctor
                           │
                           ▼
                  Upload Medical Report
                           │
                           ▼
                  FastAPI Backend (API)
                           │
            ┌──────────────┴──────────────┐
            ▼                             ▼
      Upload Service                Validation
            │
            ▼
     Store PDF (uploads/)
            │
            ▼
      PDF Parser (PyMuPDF)
            │
            ▼
      Extract Raw Clinical Text
            │
            ▼
     Cleaning & Normalization
            │
            ▼
      Chunking Service
            │
            ▼
     Embedding Model
            │
            ▼
      ChromaDB (Vector Database)
            │
            ▼
    Semantic Retrieval (RAG)
            │
            ▼
      LLM Orchestrator
     (Gemini / Groq / OpenAI)
            │
            ▼
   Clinical Reasoning Engine
            │
            ▼
     Structured Medical Report
            │
            ▼
            Doctor

```

---

# Frontend Architecture

Technology

- React
- TypeScript
- Tailwind CSS
- Vite

Responsibilities

- File Upload
- Dashboard
- Clinical Report Viewer
- Evidence Viewer
- Differential Diagnosis Matrix
- Reasoning Timeline
- Error Handling

The frontend contains no AI logic.

All intelligence resides within backend services.

---

# Backend Architecture

Technology

- FastAPI
- Python
- Pydantic

Responsibilities

- API
- Authentication (future)
- Document Processing
- AI Pipeline
- Retrieval
- Report Generation
- Logging
- Configuration

---

# Core Components

## API Layer

Responsibilities

- Request validation
- Response formatting
- Error handling
- Route management

---

## Document Intelligence

Responsibilities

- PDF parsing
- Text extraction
- Metadata extraction
- File validation

Supported Formats

- PDF

Future

- DOCX
- Images
- DICOM

---

## Clinical Entity Extraction

Transforms raw text into structured clinical data.

Example

Input

```
Platelets: 82,000
Fever for five days
```

Output

```
{
    Platelets: 82000,
    Fever: 5 Days
}
```

---

## Retrieval-Augmented Generation (RAG)

Responsibilities

- Query embedding
- Similarity search
- Context retrieval
- Evidence ranking

Knowledge Sources

- WHO
- CDC
- NIH
- Peer-reviewed literature
- Clinical guidelines

---

## Vector Database

Purpose

Stores embeddings for semantic retrieval.

Initial Choice

- ChromaDB

Future Options

- Pinecone
- Weaviate
- Qdrant

---

## LLM Provider Layer

The system is model-independent.

Supported Providers

- Google Gemini
- Groq
- Ollama

The backend communicates through a common interface, allowing providers to be swapped without affecting business logic.

---

## Clinical Reasoning Engine

Responsible for generating explainable clinical insights.

Inputs

- Extracted findings
- Retrieved evidence
- Clinical context

Outputs

- Differential diagnoses
- Supporting findings
- Contradicting findings
- Missing evidence
- Recommended investigations
- Structured summary

---

## Report Generator

Produces structured output suitable for clinician review.

Sections

- Clinical Summary
- Differential Diagnosis
- Evidence Matrix
- Guideline References
- Recommended Tests
- Confidence Assessment

---

# Data Flow

```
Doctor Uploads Report
        │
        ▼
PDF Parsing
        │
        ▼
Clinical Entity Extraction
        │
        ▼
Generate Embedding
        │
        ▼
Retrieve Relevant Medical Evidence
        │
        ▼
LLM Clinical Reasoning
        │
        ▼
Transparent Clinical Report
        │
        ▼
Frontend Dashboard
```

---

# Folder Structure

```
backend/
│
├── api/
├── config/
├── core/
├── llm/
├── rag/
├── parsers/
├── reasoning/
├── prompts/
├── models/
├── schemas/
├── services/
├── utils/
└── tests/
```

---

# Security Considerations

Current

- Input validation
- File type validation
- Request validation

Future

- JWT Authentication
- HTTPS
- Encryption at Rest
- Audit Logging
- Access Control
- Secure File Storage

---

# Error Handling Strategy

The API returns consistent JSON error responses.

Errors include

- Validation
- Parsing
- Retrieval
- LLM
- Internal Server Errors

All errors are logged.

---

# Scalability

The architecture is designed for horizontal scaling.

Future improvements

- PostgreSQL
- Redis
- Celery Workers
- Kubernetes
- Object Storage
- Distributed Vector Database

---

# Future Expansion

The reasoning engine is domain-independent.

Future medical specialties can reuse the same architecture.

Examples

- Oncology
- Cardiology
- Pulmonology
- Neurology
- Nephrology

Only the medical knowledge base changes.

---

# Design Decisions

- Retrieval-Augmented Generation instead of fine-tuning
- Explainability over black-box predictions
- Provider-independent LLM layer
- Modular services
- Structured clinical reasoning
- RESTful API
- React frontend with FastAPI backend

---

# Architectural Goals

The architecture is designed to:

- Improve maintainability
- Minimize AI hallucinations
- Increase transparency
- Enable future medical specialties
- Support production-scale deployment
- Provide a strong foundation for future healthcare AI systems

---

# Conclusion

ViroAssist is designed as an extensible Clinical Decision Support System rather than a standalone AI chatbot.

The architecture emphasizes transparency, modularity, evidence-based reasoning, and long-term scalability while remaining lightweight enough for rapid hackathon development.
