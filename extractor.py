import anthropic
from models import InvoiceModel
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

TOOLS = [
    {
        "name": "save_invoice",
        "description": "Salva i dati estratti dalla fattura",
        "input_schema": {
            "type": "object",
            "properties": {
                "fornitore": {"type": "string"},
                "partita_iva": {"type": "string"},
                "data_fattura": {"type": "string", "description": "formato YYYY-MM-DD"},
                "numero_fattura": {"type": "string"},
                "importo_netto": {"type": "number"},
                "iva": {"type": "number"},
                "totale": {"type": "number"},
                "voci": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "descrizione": {"type": "string"},
                            "quantita": {"type": "number"},
                            "unita": {"type": "string"},
                            "prezzo_unitario": {"type": "number"},
                            "totale_voce": {"type": "number"}
                        }
                    }
                }
            },
            "required": ["fornitore", "totale"]
        }
    }
]

def extract_invoice_data(text: str) -> InvoiceModel:
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        tools=TOOLS,
        tool_choice={"type": "any"},
        messages=[
            {
                "role": "user",
                "content": f"Estrai i dati da questa fattura:\n\n{text}"
            }
        ],
    )

    tool_use = next(b for b in message.content if b.type == "tool_use")
    return InvoiceModel(**tool_use.input)