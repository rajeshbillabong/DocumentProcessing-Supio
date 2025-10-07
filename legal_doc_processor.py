"""
Legal Document Processing System
Automated extraction of dates, deadlines, and actionable items from legal documents
"""

import os
import json
import re
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path
import PyPDF2
import docx
from groq import Groq
from PIL import Image
import pytesseract


class LegalDocumentProcessor:
    """
    AI-powered legal document processor that extracts dates, deadlines,
    and actionable items from various document formats.
    """

    def __init__(self, api_key: str, model: str = "llama-3.3-70b-versatile"):
        """
        Initialize the document processor with Groq API credentials.

        Args:
            api_key: Groq API key
            model: Model to use for processing (default: llama-3.3-70b-versatile)
        """
        print("*** RAJESH: COMES in init of LegalDocumentProcessor")
        self.client = Groq(api_key=api_key)
        self.model = model
        self.extraction_prompt = self._create_extraction_prompt()

    def _create_extraction_prompt(self) -> str:
        """
        Create a comprehensive prompt for extracting legal information.
        This prompt is optimized for legal document processing.
        """
        return """You are an expert legal document analyzer specializing in deadline tracking and docket management.
Your task is to analyze the provided legal document and extract ALL critical information with high precision.

**EXTRACTION REQUIREMENTS:**

1. **DATES AND DEADLINES** - Extract all date-related information:
   - Filing deadlines (responses, motions, briefs)
   - Hearing dates and court appearances
   - Discovery deadlines (interrogatories, document production, depositions)
   - Trial dates
   - Statute of limitations dates
   - Response deadlines
   - Appeal deadlines
   - Any other time-sensitive dates

2. **ACTIONABLE ITEMS** - Identify all required actions:
   - Filing requirements (what needs to be filed)
   - Response obligations (what needs to be answered)
   - Appearance requirements (who must appear where)
   - Discovery obligations (what must be produced/answered)
   - Compliance requirements
   - Payment obligations
   - Notification requirements

3. **PARTIES AND STAKEHOLDERS** - Identify:
   - Plaintiff(s) and defendant(s)
   - Attorneys and their firms
   - Judges and court officials
   - Witnesses
   - Any other relevant parties

4. **CASE INFORMATION** - Extract:
   - Case number/docket number
   - Court name and jurisdiction
   - Case type (civil, criminal, family, etc.)
   - Case caption/title
   - Judge assigned

5. **DOCUMENT METADATA** - Identify:
   - Document type (motion, order, notice, brief, etc.)
   - Filing date
   - Sender/issuer
   - Document purpose

6. **CONFIDENCE SCORING** - For each extracted item, provide:
   - HIGH: Explicitly stated with clear context
   - MEDIUM: Implied or requires minor inference
   - LOW: Ambiguous or requires significant interpretation

**OUTPUT FORMAT:**
Return ONLY valid JSON (no markdown, no code blocks, no explanations) with this exact structure:

{
  "document_type": "string",
  "case_information": {
    "case_number": "string",
    "court": "string",
    "jurisdiction": "string",
    "case_type": "string",
    "parties": {
      "plaintiffs": ["string"],
      "defendants": ["string"]
    },
    "judge": "string"
  },
  "dates_and_deadlines": [
    {
      "date": "YYYY-MM-DD",
      "original_text": "string",
      "type": "deadline|hearing|filing|discovery|trial|appeal",
      "description": "string",
      "confidence": "HIGH|MEDIUM|LOW",
      "days_from_now": "integer"
    }
  ],
  "actionable_items": [
    {
      "action": "string",
      "responsible_party": "string",
      "deadline": "YYYY-MM-DD or null",
      "priority": "CRITICAL|HIGH|MEDIUM|LOW",
      "description": "string",
      "confidence": "HIGH|MEDIUM|LOW"
    }
  ],
  "key_provisions": [
    {
      "provision": "string",
      "implication": "string",
      "confidence": "HIGH|MEDIUM|LOW"
    }
  ],
  "risk_flags": [
    {
      "risk": "string",
      "severity": "CRITICAL|HIGH|MEDIUM|LOW",
      "description": "string"
    }
  ],
  "extracted_entities": {
    "attorneys": [{"name": "string", "firm": "string", "party": "string"}],
    "witnesses": ["string"],
    "other_parties": ["string"]
  },
  "summary": "Brief 2-3 sentence summary of the document",
  "processing_metadata": {
    "extraction_confidence": "HIGH|MEDIUM|LOW",
    "ambiguities": ["string"],
    "missing_information": ["string"]
  }
}

**CRITICAL INSTRUCTIONS:**
- Return ONLY the JSON object, no markdown formatting
- If information is not found, use null or empty arrays
- ALL dates must be in YYYY-MM-DD format
- Calculate days_from_now based on today's date
- Be conservative with confidence scores - when in doubt, mark as MEDIUM or LOW
- Flag any ambiguous language in the processing_metadata
- Identify dates written as "within 30 days of service" or similar relative dates
- For relative dates, indicate in description that human verification is needed

Now analyze this document:

"""

    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file."""
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")

    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file."""
        try:
            doc = docx.Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting text from DOCX: {str(e)}")

    def extract_text_from_image(self, file_path: str) -> str:
        """Extract text from image using OCR."""
        try:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting text from image: {str(e)}")

    def extract_text_from_txt(self, file_path: str) -> str:
        """Extract text from plain text file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read().strip()
        except Exception as e:
            raise Exception(f"Error reading text file: {str(e)}")

    def ingest_document(self, file_path: str) -> str:
        """
        Ingest document and extract text based on file type.

        Args:
            file_path: Path to the document

        Returns:
            Extracted text content
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        file_extension = Path(file_path).suffix.lower()

        if file_extension == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif file_extension in ['.docx', '.doc']:
            return self.extract_text_from_docx(file_path)
        elif file_extension in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
            return self.extract_text_from_image(file_path)
        elif file_extension in ['.txt', '.text']:
            return self.extract_text_from_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")

    def process_document(self, file_path: str, output_format: str = "json") -> Dict[str, Any]:
        """
        Process a legal document and extract structured information.

        Args:
            file_path: Path to the document
            output_format: Output format (json or dict)

        Returns:
            Structured extraction results
        """
        try:
            # Step 1: Ingest document
            print(f"📄 Ingesting document: {file_path}")
            text_content = self.ingest_document(file_path)

            if not text_content:
                return {
                    "error": "No text content extracted",
                    "file_path": file_path
                }

            print(f"✓ Extracted {len(text_content)} characters")

            # Step 2: Process with AI
            print(f"🤖 Processing with Groq AI ({self.model})...")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a legal document analysis expert. Return only valid JSON."
                    },
                    {
                        "role": "user",
                        "content": f"{self.extraction_prompt}\n\n{text_content}"
                    }
                ],
                temperature=0.1,  # Low temperature for consistency
                max_tokens=4000,
                top_p=0.9
            )

            # Extract response
            ai_response = response.choices[0].message.content.strip()

            # Clean up response (remove markdown code blocks if present)
            ai_response = re.sub(r'^```json\s*', '', ai_response)
            ai_response = re.sub(r'^```\s*', '', ai_response)
            ai_response = re.sub(r'\s*```$', '', ai_response)

            # Parse JSON
            try:
                result = json.loads(ai_response)
            except json.JSONDecodeError as e:
                print(f"⚠️  JSON parsing error: {e}")
                print(f"Response: {ai_response[:500]}")
                result = {
                    "error": "Failed to parse AI response",
                    "raw_response": ai_response
                }

            # Add metadata
            result["processing_info"] = {
                "file_path": file_path,
                "file_name": Path(file_path).name,
                "processed_at": datetime.now().isoformat(),
                "model_used": self.model,
                "text_length": len(text_content)
            }

            print("✓ Processing complete")

            return result

        except Exception as e:
            return {
                "error": str(e),
                "file_path": file_path,
                "traceback": str(e)
            }

    def process_batch(self, file_paths: List[str]) -> List[Dict[str, Any]]:
        """
        Process multiple documents in batch.

        Args:
            file_paths: List of file paths to process

        Returns:
            List of extraction results
        """
        results = []
        for i, file_path in enumerate(file_paths, 1):
            print(f"\n{'='*60}")
            print(f"Processing document {i}/{len(file_paths)}")
            print(f"{'='*60}")
            result = self.process_document(file_path)
            results.append(result)
        return results

    def save_results(self, results: Dict[str, Any], output_path: str):
        """Save extraction results to file."""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"💾 Results saved to: {output_path}")

    def generate_report(self, results: Dict[str, Any]) -> str:
        """Generate a human-readable report from extraction results."""
        report = []
        report.append("=" * 80)
        report.append("LEGAL DOCUMENT ANALYSIS REPORT")
        report.append("=" * 80)
        report.append("")

        # Case Information
        if "case_information" in results:
            report.append("📋 CASE INFORMATION")
            report.append("-" * 80)
            case_info = results["case_information"]
            for key, value in case_info.items():
                if value and value != "null":
                    report.append(f"  {key.replace('_', ' ').title()}: {value}")
            report.append("")

        # Critical Deadlines
        if "dates_and_deadlines" in results and results["dates_and_deadlines"]:
            report.append("⏰ CRITICAL DATES & DEADLINES")
            report.append("-" * 80)
            for deadline in sorted(results["dates_and_deadlines"],
                                 key=lambda x: x.get("date", "")):
                date = deadline.get("date", "Unknown")
                desc = deadline.get("description", "No description")
                conf = deadline.get("confidence", "UNKNOWN")
                days = deadline.get("days_from_now", "?")
                report.append(f"  📅 {date} ({days} days) - {desc}")
                report.append(f"     Confidence: {conf}")
                report.append("")

        # Actionable Items
        if "actionable_items" in results and results["actionable_items"]:
            report.append("✅ ACTIONABLE ITEMS")
            report.append("-" * 80)
            for item in results["actionable_items"]:
                action = item.get("action", "Unknown action")
                priority = item.get("priority", "UNKNOWN")
                deadline = item.get("deadline", "No deadline")
                report.append(f"  • {action}")
                report.append(f"    Priority: {priority} | Deadline: {deadline}")
                report.append("")

        # Risk Flags
        if "risk_flags" in results and results["risk_flags"]:
            report.append("⚠️  RISK FLAGS")
            report.append("-" * 80)
            for risk in results["risk_flags"]:
                report.append(f"  • [{risk.get('severity', 'UNKNOWN')}] {risk.get('risk', '')}")
                report.append(f"    {risk.get('description', '')}")
                report.append("")

        # Summary
        if "summary" in results:
            report.append("📝 SUMMARY")
            report.append("-" * 80)
            report.append(f"  {results['summary']}")
            report.append("")

        report.append("=" * 80)
        return "\n".join(report)


def main():
    """Main function to demonstrate usage."""
    import argparse

    parser = argparse.ArgumentParser(description="Legal Document Processing System")
    parser.add_argument("file_path", help="Path to the document to process")
    parser.add_argument("--output", "-o", help="Output file path for JSON results")
    parser.add_argument("--api-key", help="Groq API key (or set GROQ_API_KEY env var)")
    parser.add_argument("--model", default="llama-3.3-70b-versatile",
                       help="Groq model to use")
    parser.add_argument("--report", action="store_true",
                       help="Generate human-readable report")

    args = parser.parse_args()

    # Get API key
    api_key = args.api_key or os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ Error: GROQ_API_KEY not provided")
        print("   Set via --api-key argument or GROQ_API_KEY environment variable")
        return

    # Initialize processor
    processor = LegalDocumentProcessor(api_key=api_key, model=args.model)

    # Process document
    results = processor.process_document(args.file_path)

    # Save results
    if args.output:
        processor.save_results(results, args.output)
    else:
        print("\n" + json.dumps(results, indent=2))

    # Generate report if requested
    if args.report:
        report = processor.generate_report(results)
        print("\n" + report)


if __name__ == "__main__":
    main()
