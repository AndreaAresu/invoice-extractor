# 🧾 Invoice Extractor

A Python tool that extracts structured data from Italian construction invoices using Claude AI.

Built as a proof of concept inspired by [Pillar](https://www.pillar.so) — a fintech startup digitizing financial operations for construction companies.

---

## How it works

1. Reads a PDF invoice using PyMuPDF
2. Sends the extracted text to Claude via the Anthropic API
3. Uses **tool use** to force structured JSON output — no fragile regex or markdown parsing
4. Validates the result with Pydantic and saves it as JSON

---

## Output example

```json
{
  "fornitore": "Edil Bianchi Costruzioni Srl",
  "partita_iva": "IT09876543210",
  "data_fattura": "2024-03-15",
  "numero_fattura": "FT-2024-087",
  "importo_netto": 15530.0,
  "iva": 3416.6,
  "totale": 18946.6,
  "voci": [
    {
      "descrizione": "Calcestruzzo C25/30",
      "quantita": 15.0,
      "unita": "m³",
      "prezzo_unitario": 480.0,
      "totale_voce": 7200.0
    }
  ]
}
```

---

## Project structure

```
invoice-extractor/
├── main.py              # Entry point
├── extractor.py         # Claude API call with tool use
├── pdf_reader.py        # PDF → text
├── models.py            # Pydantic output schema
├── sample_invoices/     # Test PDFs
├── pyproject.toml
└── .env                 # ANTHROPIC_API_KEY (not committed)
```

---

## Setup

**Requirements:** Python 3.11+, [uv](https://github.com/astral-sh/uv)

```bash
git clone https://github.com/AndreaAresu/invoice-extractor
cd invoice-extractor
uv sync
```

Create a `.env` file:

```
ANTHROPIC_API_KEY=your_key_here
```

---

## Usage

```bash
uv run python main.py sample_invoices/fattura_esempio.pdf
```

The extracted data is printed to stdout and saved as `<filename>_output.json`.

---

## Technical decisions

**Why tool use instead of prompt-based JSON?**  
Claude's tool use API guarantees structured output at the API level — no need to strip markdown, handle empty responses, or write fragile JSON parsers. The schema is enforced before the response even arrives.

**Why Pydantic?**  
All fields are typed and validated. Optional fields handle real-world invoices where data is missing or inconsistent.

---

## What's next

- [ ] Support for scanned PDFs (OCR)
- [ ] Batch processing of multiple invoices
- [ ] Export to CSV / Google Sheets
- [ ] Support for DDT (delivery notes) and other construction documents