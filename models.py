from pydantic import BaseModel
from typing import Optional

class VocefatturaModel(BaseModel):
    descrizione: str
    quantita: Optional[float] = None
    unita: Optional[str] = None
    prezzo_unitario: Optional[float] = None
    totale_voce: Optional[float] = None

class InvoiceModel(BaseModel):
    fornitore: str
    partita_iva: Optional[str] = None
    data_fattura: Optional[str] = None
    numero_fattura: Optional[str] = None
    importo_netto: Optional[float] = None
    iva: Optional[float] = None
    totale: Optional[float] = None
    voci: list[VocefatturaModel] = []