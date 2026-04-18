import anthropic
import json
from models import InvoiceModel

client = anthropic.Anthropic()

SYSTEM_PROMPT = """Sei un esperto contabile italiano. 
Estrai i dati strutturati dalla fattura fornita e restituisci SOLO un oggetto JSON valido, 
senza testo aggiuntivo, senza markdown, senza backtick.
I campi numerici devono essere numeri, non stringhe.
Le date nel formato YYYY-MM-DD."""

def extract_invoice_data(text: str) -> InvoiceModel:
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"""Estrai i dati da questa fattura e restituisci un JSON con questi campi:
- fornitore (string)
- partita_iva (string)
- data_fattura (string, formato YYYY-MM-DD)
- numero_fattura (string)
- importo_netto (float)
- iva (float)
- totale (float)
- voci (lista di oggetti con: descrizione, quantita, unita, prezzo_unitario, totale_voce)

Testo della fattura:
{text}"""
            }
        ],
        system=SYSTEM_PROMPT,
    )
    
    raw = message.content[0].text
    data = json.loads(raw)
    return InvoiceModel(**data)