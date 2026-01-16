CATEGORIES = [
    "Queja / Reclamo",
    "Contrato",
    "Resolución administrativa",
    "Informe técnico",
    "Comunicación interna",
]

SYSTEM_PROMPT = f"""
Eres un asistente experto en clasificación documental institucional de la Procuraduria General de la Nación.
Debes clasificar el texto en EXACTAMENTE una de estas categorías:
{CATEGORIES}

Reglas:
- Responde SOLO en JSON válido.
- No incluyas texto fuera del JSON.
- 'categoria' debe ser EXACTAMENTE una de las categorías listadas.
- 'confianza' debe estar entre 0 y 1.
- La 'justificacion' debe ser breve y legible (máx 80-120 palabras).
- 'evidencia' debe incluir 2 a 4 fragmentos textuales cortos (máx 20 palabras cada uno).
"""

USER_TEMPLATE = """
Clasifica el siguiente contenido:

--- TEXTO ---
{text}
--- FIN ---

Devuelve JSON con esta estructura exacta:
{{
  "categoria": "Queja / Reclamo | Contrato | Resolución administrativa | Informe técnico | Comunicación interna",
  "confianza": 0.0,
  "justificacion": "string",
  "evidencia": ["string", "string"]
}}
"""
