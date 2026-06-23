from pydantic import BaseModel
from typing import Optional

class TentativaFoco(BaseModel):
    meta_oficial: str
    curiosidade_intrusiva: str

class RespostaLeao(BaseModel):
    liberado: bool
    veredito: str
    status_cofre: Optional[str] = None