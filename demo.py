#!/usr/bin/env python3
"""
Quick demo script for Legal Document Processing System
Processes all sample documents and generates reports
"""

from dotenv import load_dotenv
import os
from legal_doc_processor import LegalDocumentProcessor

load_dotenv()
def main():
    # Get API key from environment
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ Error: GROQ_API_KEY environment variable not set")
        print("   Run: export GROQ_API_KEY='your_key_here'")
        return

    print("="*80)
    print("LEGAL DOCUMENT PROCESSING SYSTEM - DEMO")
    print("="*80)
    print()

    # Initialize processor
    print("🚀 Initializing AI processor with Groq llama-3.3-70b-versatile...")
    processor = LegalDocumentProcessor(api_key=api_key)
    print("✓ Processor initialized\n")

    # Sample documents
    sample_docs = [
       ("sample_documents/PDF_Court_Order.pdf", "PDF Court Order"),
       ("sample_documents/court_order_sample.txt", "Court Order"),
       ("sample_documents/motion_to_compel_sample.txt", "Motion to Compel"),
       ("sample_documents/subpoena_sample.txt", "Subpoena Duces Tecum")
    ]

    results_list = []

    for file_path, doc_type in sample_docs:
        if not os.path.exists(file_path):
            print(f"⚠️  Skipping {doc_type}: File not found")
            continue

        print("="*80)
        print(f"Processing: {doc_type}")
        print("="*80)

        # Process document
        results = processor.process_document(file_path)

        if "error" in results:
            print(f"❌ Error processing {doc_type}: {results['error']}\n")
            continue

        # Save results
        output_file = f"output/{doc_type.lower().replace(' ', '_')}_demo.json"
        processor.save_results(results, output_file)

        # Generate and display report
        report = processor.generate_report(results)
        print(report)
        print()

        results_list.append({
            "document": doc_type,
            "dates_found": len(results.get("dates_and_deadlines", [])),
            "actions_found": len(results.get("actionable_items", [])),
            "risks_flagged": len(results.get("risk_flags", []))
        })

    # Summary
    print("="*80)
    print("DEMO COMPLETE - SUMMARY")
    print("="*80)
    print()
    print("Documents Processed:")
    for result in results_list:
        print(f"\n📄 {result['document']}")
        print(f"   • Dates/Deadlines: {result['dates_found']}")
        print(f"   • Actionable Items: {result['actions_found']}")
        print(f"   • Risk Flags: {result['risks_flagged']}")

    print("\n" + "="*80)
    print("✅ All results saved to output/ directory")
    print("="*80)

if __name__ == "__main__":
    main()
