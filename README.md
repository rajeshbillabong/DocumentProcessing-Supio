# Legal Document Processing System

> **AI-Powered Automated Extraction of Dates, Deadlines, and Actionable Items from Legal Documents**

A production-ready system designed to solve a critical pain point in legal operations: tracking deadlines and obligations from legal documents. Built for the Supio AI Technical Challenge.

---

## 🎯 Problem Statement

Law firms process hundreds of documents daily—court orders, motions, notices, subpoenas—each containing time-sensitive information. Missing a single deadline can result in:

- **Malpractice liability** (missed statute of limitations)
- **Case dismissal** (failure to respond to motions)
- **Contempt of court** (missed hearing dates)
- **Loss of client trust and reputation**

**Current Practice:** Most firms use **docket management systems** combined with manual review. Paralegals and legal assistants manually read each document and enter dates into calendaring systems—a time-consuming, error-prone process.

**The Stakes:** According to legal malpractice data, calendar/deadline errors are among the top causes of malpractice claims, with average claim costs exceeding $100,000.

---

## ✨ Solution Overview

This system uses **AI-powered extraction** (via Groq's LLM APIs) to automatically:

1. **Ingest** documents in multiple formats (PDF, DOCX, scanned images)
2. **Extract** all critical information:
   - Filing deadlines and response dates
   - Hearing and trial dates
   - Discovery deadlines
   - Compliance obligations
   - Parties and case information
3. **Structure** the information with confidence scores
4. **Flag** risks and ambiguities requiring human review

---

## 🏗️ Technical Architecture

```
┌─────────────────┐
│  Input Documents │
│  (PDF/DOCX/IMG) │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│  Document Ingestion │
│  - PyPDF2 (PDF)     │
│  - python-docx      │
│  - Tesseract (OCR)  │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│   Text Extraction   │
│   & Preprocessing   │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│    Groq AI Model    │
│  (llama-3.1-70b)    │
│  + Custom Prompt    │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│ Structured Output   │
│  - Dates/Deadlines  │
│  - Actionable Items │
│  - Confidence Score │
│  - Risk Flags       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  JSON Export +      │
│  Human Report       │
└─────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Groq API key ([Get one here](https://console.groq.com))
- Tesseract OCR (for image processing)

### Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Tesseract OCR** (for image processing):

   **macOS:**
   ```bash
   brew install tesseract
   ```

   **Ubuntu/Debian:**
   ```bash
   sudo apt-get install tesseract-ocr
   ```

   **Windows:**
   Download from: https://github.com/UB-Mannheim/tesseract/wiki

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your Groq API key
   ```

   Or export directly:
   ```bash
   export GROQ_API_KEY="your_api_key_here"
   ```

---

## 💡 Usage

### Basic Usage

Process a single document:

```bash
python legal_doc_processor.py sample_documents/court_order_sample.txt
```

### Save Results to File

```bash
python legal_doc_processor.py sample_documents/motion_to_compel_sample.txt -o output/results.json
```

### Generate Human-Readable Report

```bash
python legal_doc_processor.py sample_documents/subpoena_sample.txt --report
```

### Specify Custom Model

```bash
python legal_doc_processor.py document.pdf --model llama-3.1-8b-instant
```

### Use as a Python Library

```python
from legal_doc_processor import LegalDocumentProcessor

# Initialize
processor = LegalDocumentProcessor(
    api_key="YOUR_GROQ_KEY",
    model="llama-3.1-70b-versatile"
)

# Process document
results = processor.process_document("path/to/document.pdf")

# Generate report
report = processor.generate_report(results)
print(report)

# Save results
processor.save_results(results, "output.json")
```

---

## 📊 Output Format

The system produces structured JSON output with the following sections:

```json
{
  "document_type": "Court Order",
  "case_information": {
    "case_number": "23-CV-12345",
    "court": "Superior Court of California",
    "parties": {
      "plaintiffs": ["John Doe"],
      "defendants": ["Acme Corporation"]
    }
  },
  "dates_and_deadlines": [
    {
      "date": "2025-11-20",
      "type": "deadline",
      "description": "Opposition brief due",
      "confidence": "HIGH",
      "days_from_now": 46
    }
  ],
  "actionable_items": [
    {
      "action": "File opposition brief",
      "responsible_party": "Defendant",
      "deadline": "2025-11-20",
      "priority": "CRITICAL",
      "confidence": "HIGH"
    }
  ],
  "risk_flags": [
    {
      "risk": "Tight deadline for discovery completion",
      "severity": "HIGH",
      "description": "Only 3 weeks until discovery cutoff"
    }
  ]
}
```

---

## 🎯 Key Features

### 1. **Multi-Format Document Ingestion**
- ✅ PDF files (native and scanned)
- ✅ Microsoft Word (.docx, .doc)
- ✅ Scanned images (PNG, JPG, TIFF) via OCR
- ✅ Plain text files

### 2. **Comprehensive Information Extraction**
- 📅 All date types (deadlines, hearings, trials, discovery)
- ⚡ Actionable items with priority levels
- 👥 Party identification (plaintiffs, defendants, attorneys)
- 📋 Case information (numbers, courts, jurisdictions)
- ⚠️ Risk flags and ambiguities

### 3. **Confidence Scoring**
- **HIGH**: Explicitly stated information
- **MEDIUM**: Implied or requires minor inference
- **LOW**: Ambiguous or needs human verification

### 4. **Intelligent Date Handling**
- Converts relative dates ("within 30 days")
- Calculates days until deadline
- Flags date ambiguities
- Handles multiple date formats

### 5. **Production-Ready Error Handling**
- Graceful failures with detailed error messages
- Handles malformed documents
- OCR fallback for scanned documents
- JSON parsing error recovery

---

## 🔧 Edge Cases Handled

### 1. **Relative Dates**
**Example:** "within 30 days of service"
- **Handling:** Flags for human review, explains in description
- **Confidence:** Marked as MEDIUM or LOW

### 2. **Ambiguous Dates**
**Example:** "on or before the hearing date"
- **Handling:** Extracts both dates, flags dependency
- **Output:** Includes note in `processing_metadata.ambiguities`

### 3. **Multiple Date Formats**
- "December 15, 2025"
- "12/15/2025"
- "15-Dec-25"
- **Handling:** All normalized to YYYY-MM-DD

### 4. **Scanned/Poor Quality Documents**
- **Handling:** OCR extraction with confidence annotation
- **Risk Flag:** "OCR extraction - recommend manual verification"

### 5. **Missing Information**
**Example:** No case number present
- **Handling:** Fields set to `null`, noted in `missing_information`

### 6. **Conflicting Information**
**Example:** Two different dates mentioned for same deadline
- **Handling:** Extracts both, flags as HIGH risk for review

### 7. **Legal Jargon & Abbreviations**
- "MTD" (Motion to Dismiss)
- "MSJ" (Motion for Summary Judgment)
- **Handling:** AI model trained on legal terminology

### 8. **Cross-References**
**Example:** "as set forth in Exhibit A"
- **Handling:** Flags need for exhibit review

### 9. **Conditional Deadlines**
**Example:** "If defendant files X, plaintiff must respond within Y days"
- **Handling:** Extracts both conditions and deadlines

### 10. **Time Zones & Business Days**
**Example:** "5 business days" vs "5 calendar days"
- **Handling:** Preserves distinction in description

---

## 🧪 Testing with Sample Documents

Three sample documents are included:

1. **`court_order_sample.txt`** - Complex court order with multiple deadlines
2. **`motion_to_compel_sample.txt`** - Discovery motion with cascading dates
3. **`subpoena_sample.txt`** - Third-party subpoena with compliance deadlines

### Run Tests:

```bash
# Test 1: Court Order
python legal_doc_processor.py sample_documents/court_order_sample.txt --report

# Test 2: Motion to Compel
python legal_doc_processor.py sample_documents/motion_to_compel_sample.txt -o output/motion_results.json

# Test 3: Subpoena
python legal_doc_processor.py sample_documents/subpoena_sample.txt --report
```

---
 