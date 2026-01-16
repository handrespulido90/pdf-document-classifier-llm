# src/llm_client.py
import os
import json
from collections import Counter
from openai import AzureOpenAI

from src.prompts import SYSTEM_PROMPT, USER_TEMPLATE
from src.schema import ChunkVote, ClassificationResult


def _require_env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Falta variable de entorno: {name}")
    return v


def _client() -> AzureOpenAI:
    return AzureOpenAI(
        azure_endpoint=_require_env("AZURE_OPENAI_ENDPOINT"),
        api_key=_require_env("AZURE_OPENAI_API_KEY"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
    )


def _classify_one_chunk(text: str) -> dict:
    deployment = _require_env("AZURE_OPENAI_DEPLOYMENT")
    resp = _client().chat.completions.create(
    model=deployment,
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": USER_TEMPLATE.format(text=text[:12000])},
    ],
    response_format={"type": "json_object"},
)
    content = (resp.choices[0].message.content or "").strip()
    return json.loads(content)  # simple: exige JSON estricto


def classify_text_chunks(chunks: list[str]) -> ClassificationResult:
    votes = []
    for ch in chunks:
        out = _classify_one_chunk(ch)
        votes.append(
            ChunkVote(
                categoria=out["categoria"],
                confianza=float(out.get("confianza", 0.7)),
                evidencia=list(out.get("evidencia", []))[:4],
            )
        )

    counts = Counter(v.categoria for v in votes)
    categoria_final = counts.most_common(1)[0][0]

    winners = [v for v in votes if v.categoria == categoria_final]
    best = max(winners, key=lambda x: x.confianza)

        # Evidencias: juntar evidencias de chunks ganadores, sin duplicados
    evidencias = []
    for v in votes:
        if v.categoria == categoria_final:
            evidencias.extend(v.evidencia)
    evidencias = list(dict.fromkeys(evidencias))[:4]

    # Justificación final (legible)
    justificacion = (
        f"Se clasifica como '{categoria_final}' porque el contenido contiene indicios "
        f"típicos de esta categoría. Evidencias: " + " | ".join(evidencias)
    )

    return ClassificationResult(
        categoria_final=categoria_final,
        confianza_final=round(float(best.confianza), 2),
        justificacion=justificacion,
        votos=votes,
    )
