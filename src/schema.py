# src/schema.py
from pydantic import BaseModel, Field
from typing import List, Literal

Category = Literal[
    "Queja / Reclamo",
    "Contrato",
    "Resolución administrativa",
    "Informe técnico",
    "Comunicación interna",
]

class ChunkVote(BaseModel):
    categoria: Category
    confianza: float = Field(ge=0, le=1)
    evidencia: List[str] = Field(default_factory=list)

class ClassificationResult(BaseModel):
    categoria_final: Category
    confianza_final: float = Field(ge=0, le=1)
    justificacion: str
    votos: List[ChunkVote]
