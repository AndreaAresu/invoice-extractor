import sys
import json
from pathlib import Path
from pdf_reader import extract_text_from_pdf
from extractor import extract_invoice_data

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <path_fattura.pdf>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    
    print(f"Lettura PDF: {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    
    print("Estrazione dati con Claude...")
    invoice = extract_invoice_data(text)
    
    output_path = Path(pdf_path).stem + "_output.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(invoice.model_dump(), f, indent=2, ensure_ascii=False)
    
    print(f"\nDati estratti e salvati in: {output_path}")
    print(json.dumps(invoice.model_dump(), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()