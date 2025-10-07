# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set API Key
```bash
export GROQ_API_KEY="YOUR_GROQ_KEY" 
```

### Step 3: Run Demo
```bash
python demo.py
```

---

## 📝 Basic Usage

### Process a Single Document
```bash
python legal_doc_processor.py sample_documents/court_order_sample.txt --report
```

### Save Results to File
```bash
python legal_doc_processor.py document.pdf -o output/results.json
```

### Generate Human-Readable Report
```bash
python legal_doc_processor.py document.pdf --report
```

---

## 🧪 Test with Samples

Three sample documents are included:

1. **Court Order** - Multiple deadlines and discovery requirements
   ```bash
   python legal_doc_processor.py sample_documents/court_order_sample.txt --report
   ```

2. **Motion to Compel** - Discovery dispute with cascading dates
   ```bash
   python legal_doc_processor.py sample_documents/motion_to_compel_sample.txt --report
   ```

3. **Subpoena** - Third-party document production
   ```bash
   python legal_doc_processor.py sample_documents/subpoena_sample.txt --report
   ```

---

## 🔧 Configuration

### Environment Variables
```bash
# Required
export GROQ_API_KEY=YOUR_GROQ_KEY

# Optional
export GROQ_MODEL="llama-3.3-70b-versatile"
```

### Supported Models
- `llama-3.3-70b-versatile` (default, recommended)
- `llama-3.1-8b-instant` (faster, lower accuracy)
- `mixtral-8x7b-32768` (for long documents)

---

## 📚 What Gets Extracted

### ✅ Dates & Deadlines
- Filing deadlines
- Hearing dates
- Trial dates
- Discovery deadlines
- Appeal deadlines

### ✅ Actionable Items
- Required filings
- Response obligations
- Appearance requirements
- Discovery obligations
- Compliance requirements

### ✅ Case Information
- Case numbers
- Court names
- Parties (plaintiffs, defendants)
- Attorneys and firms
- Judges

### ✅ Risk Flags
- Missed deadline risks
- Ambiguous language
- Conflicting information
- Compliance issues

---

## 📊 Output Format

Results are saved as JSON with this structure:

```json
{
  "case_information": {...},
  "dates_and_deadlines": [{
    "date": "2025-12-15",
    "type": "hearing",
    "description": "...",
    "confidence": "HIGH"
  }],
  "actionable_items": [{
    "action": "...",
    "priority": "CRITICAL",
    "deadline": "2025-11-20"
  }],
  "risk_flags": [...]
}
```

---

## 🐛 Troubleshooting

### Error: "GROQ_API_KEY not provided"
**Solution:**
```bash
export GROQ_API_KEY="YOUR_GROQ_KEY"
```

### Error: "No module named 'groq'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Error: Model decommissioned
**Solution:** Update model name in command:
```bash
python legal_doc_processor.py document.pdf --model llama-3.3-70b-versatile
```

---

## 📖 Full Documentation

See [README.md](README.md) for:
- Detailed architecture
- Edge case handling
- Production considerations
- API reference
- Advanced usage

---

## 🎯 Need Help?

1. Check [README.md](README.md) for detailed docs
2. Review [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for overview
3. Examine sample outputs in `output/` directory
4. Test with provided samples in `sample_documents/`

---

**Ready to process legal documents? Run `python demo.py` to see it in action!**
