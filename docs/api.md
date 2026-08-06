# API Documentation

# ViroAssist API

Version: 1.0

Status: Draft

Base URL

```
http://localhost:8000/api/v1
```

---

# Overview

The ViroAssist API provides endpoints for uploading clinical documents,
processing medical reports, retrieving evidence, generating transparent
clinical reasoning, and monitoring application health.

The API follows REST principles and returns JSON responses.

---

# Response Format

## Success

```json
{
    "success": true,
    "data": {},
    "message": "Operation completed successfully."
}
```

---

## Error

```json
{
    "success": false,
    "error": {
        "code": 400,
        "message": "Invalid request."
    }
}
```

---

# Authentication

Current Status

Not implemented (Hackathon Version)

Future

- JWT Authentication
- OAuth2
- Role Based Access Control

---

# API Endpoints

---

# Health

## Check Server Status

GET

```
/health
```

Description

Returns server status.

Response

```json
{
    "status": "healthy"
}
```

Status Codes

| Code | Meaning |
|------|----------|
|200|Server Running|

---

# Upload Clinical Document

POST

```
/upload
```

Description

Uploads a clinical document for processing.

Supported Formats

- PDF
- TXT

Future

- DOCX
- Images
- DICOM

Request

Multipart Form Data

Field

```
file
```

Example Response

```json
{
    "document_id":"abc123",
    "filename":"cbc_report.pdf",
    "status":"uploaded"
}
```

Status Codes

|Code|Meaning|
|----|--------|
|201|Upload Successful|
|400|Invalid File|
|500|Internal Error|

---

# Analyze Report

POST

```
/analyze
```

Description

Runs the complete AI pipeline.

Pipeline

Document

↓

Parsing

↓

Clinical Entity Extraction

↓

Evidence Retrieval

↓

Clinical Reasoning

↓

Report Generation

Request

```json
{
    "document_id":"abc123"
}
```

Example Response

```json
{
  "report_id":"rep001",
  "status":"completed"
}
```

---

# Retrieve Clinical Report

GET

```
/report/{report_id}
```

Description

Returns the completed clinical report.

Example Response

```json
{
  "report_id":"rep001",
  "clinical_summary":"...",
  "differential_diagnosis":[],
  "supporting_evidence":[],
  "recommended_tests":[]
}
```

---

# Retrieve Parsed Clinical Entities

GET

```
/entities/{document_id}
```

Description

Returns extracted clinical entities.

Example

```json
{
    "platelets":"82000",
    "wbc":"3100",
    "hemoglobin":"13.8",
    "fever":"5 days"
}
```

---

# Retrieve Retrieved Evidence

GET

```
/evidence/{report_id}
```

Description

Returns medical literature used during reasoning.

Example

```json
{
    "sources":[
        {
            "title":"WHO Dengue Guidelines",
            "confidence":0.94
        }
    ]
}
```

---

# Differential Diagnosis

GET

```
/diagnosis/{report_id}
```

Description

Returns ranked possible viral diseases.

Example

```json
{
    "diagnoses":[
        {
            "disease":"Dengue",
            "confidence":0.89
        },
        {
            "disease":"Chikungunya",
            "confidence":0.54
        }
    ]
}
```

---

# Clinical Reasoning

GET

```
/reasoning/{report_id}
```

Description

Returns transparent reasoning produced by the AI.

Example

```json
{
    "supporting_findings":[],
    "contradicting_findings":[],
    "missing_information":[],
    "recommended_next_steps":[]
}
```

---

# Session Information

GET

```
/session/{session_id}
```

Description

Returns metadata about the current analysis session.

---

# Delete Session

DELETE

```
/session/{session_id}
```

Description

Deletes all temporary data for the selected session.

Future Feature

---

# Error Codes

|Code|Description|
|----|-----------|
|200|Success|
|201|Created|
|400|Bad Request|
|401|Unauthorized|
|403|Forbidden|
|404|Not Found|
|413|File Too Large|
|415|Unsupported File Type|
|422|Validation Error|
|429|Rate Limit|
|500|Internal Server Error|

---

# Future Endpoints

These endpoints are planned for future releases.

```
POST /chat

POST /compare

POST /timeline

GET /guidelines

GET /citations

POST /feedback

GET /statistics

POST /export/pdf

POST /export/docx
```

---

# API Versioning

Current Version

```
v1
```

Future

```
v2
```

Breaking changes will always be introduced through a new API version.

---

# Design Principles

- RESTful architecture
- JSON responses
- Stateless requests
- Modular endpoints
- Clear error messages
- Consistent response schema
- Versioned API
- Extensible design

---

# Notes

The API is designed around the philosophy of **Transparent Clinical Reasoning**.

Rather than returning only a diagnosis, endpoints are structured to expose the intermediate reasoning process, supporting evidence, conflicting findings, missing information, and recommended next steps.

This enables the API to function as a Clinical Decision Support System rather than a black-box prediction service.
