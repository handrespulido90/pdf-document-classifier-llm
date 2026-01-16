# Clasificador Automático de Documentos PDF con LLMs (Azure OpenAI)

## 1. Descripción general

Este proyecto implementa una solución de clasificación automática de documentos PDF utilizando Modelos de Lenguaje de Gran Escala (LLMs) consumidos desde Azure OpenAI.

La solución permite:

- Cargar documentos PDF desde línea de comandos
- Extraer y limpiar su contenido textual
- Analizar semánticamente el documento usando un LLM
- Clasificarlo automáticamente en una categoría predefinida
- Generar una justificación legible basada en evidencia del texto
- Manejar documentos largos mediante chunking
- Producir resultados reproducibles y verificables

La solución cumple con los criterios definidos en la **Prueba Técnica – Desarrollo de Proyecto de IA (Linux o Microsoft Azure)**.

---

## 2. Problema que resuelve

Las organizaciones reciben diariamente grandes volúmenes de documentos PDF (contratos, resoluciones, quejas, informes, etc.) que deben ser clasificados manualmente, lo cual genera:

- Procesos lentos
- Errores humanos
- Dificultad para escalar
- Dependencia de personal especializado

Este proyecto automatiza la clasificación inicial, facilitando el enrutamiento, priorización y análisis posterior de los documentos.

---

## 3. Categorías de clasificación

El sistema clasifica los documentos en una de las siguientes categorías:

- Queja / Reclamo
- Contrato
- Resolución administrativa
- Informe técnico
- Comunicación interna

Las categorías están definidas explícitamente en el prompt para garantizar consistencia y trazabilidad.

---

## 4. Arquitectura

Arquitectura lógica del proceso:

1. Ingesta del documento PDF desde la línea de comandos
2. Extracción del texto usando PyMuPDF
3. Limpieza y normalización del contenido
4. Segmentación del texto en *chunks*
5. Clasificación semántica de cada *chunk* mediante Azure OpenAI
6. Agregación de resultados por votación
7. Generación de salida estructurada en formato JSONL

El detalle completo de la arquitectura lógica y física se documenta en el archivo `docs/architecture.md`.

---

## 5. Tecnologías utilizadas

- Python 3.9 o superior
- Azure OpenAI
- PyMuPDF
- python-dotenv
- argparse
- pydantic

---

## 6. Estructura del proyecto

```text
.
├── main.py
├── requirements.txt
├── .env
├── src/
│   ├── pdf_reader.py
│   ├── text_prep.py
│   ├── chunking.py
│   ├── classifier_llm_client.py
│   ├── prompts.py
│   └── schema.py
├── data/
│   └── samples/
├── outputs/
│   └── results.jsonl
└── docs/
    └── architecture.md
```

---

## 7. Requisitos previos

- Python 3.9 o superior
- Acceso a Azure OpenAI
- *Deployment* activo de un modelo GPT en Azure

---

## 8. Instalación

Crear un entorno virtual e instalar dependencias:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
# .venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

---

## 9. Configuración del entorno

Crear un archivo `.env`

Variables requeridas:

```env
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_DEPLOYMENT=gpt-deployment-name
```

Las credenciales se manejan exclusivamente mediante variables de entorno.  
No se exponen API Keys directamente en el código fuente.
Para efectos de esta prueba se pueden enviar las credenciales de acceso de una cuenta dummy que se creo exclusiva para esta prueba, solicitarmelas por chat o en la entrevista propiamente.

---

## 10. Ejecución de la solución

Ejecución básica desde la línea de comandos:

```bash
python main.py --file data/samples/ejemplo.pdf
```

---

## 11. Manejo de documentos largos

Para documentos extensos, el texto se divide en *chunks* de tamaño configurable:

- `max_chars`: tamaño máximo de cada segmento
- `overlap`: solapamiento entre segmentos para preservar contexto

Cada *chunk* es clasificado de forma independiente y la categoría final se determina mediante votación mayoritaria.

---

## 12. Formato de salida

Los resultados se almacenan en el archivo `outputs/results.jsonl` con la siguiente estructura (una línea JSON por documento):

```json
{
  "categoria_final": "Contrato",
  "confianza_final": 0.95,
  "justificacion": "Se clasifica como 'Contrato' porque el contenido contiene indicios típicos de esta categoría, tales como referencias a cláusulas, objeto contractual, vigencia, obligaciones de las partes y condiciones legales.",
  "votos": [
    {
      "categoria": "Contrato",
      "confianza": 0.95,
      "evidencia": [
        "CONTRATO DE PRESTACIÓN DE SERVICIOS",
        "El presente Contrato celebrado el 29 de octubre de 2020",
        "El objeto del contrato es la prestación de servicios profesionales",
        "El contrato entrará en vigencia a partir de la firma"
      ]
    },
    {
      "categoria": "Contrato",
      "confianza": 0.9,
      "evidencia": [
        "según lo estipulado en la cláusula correspondiente",
        "el contratista deberá entregar los informes acordados",
        "las obligaciones y responsabilidades de las partes"
      ]
    }
  ]
}
```

**Descripción de campos:**

- `categoria_final`: categoría final asignada al documento, determinada a partir de la agregación de resultados parciales.
- `confianza_final`: valor numérico entre 0 y 1 que representa la confianza global estimada de la clasificación.
- `justificacion`: explicación legible y consolidada de por qué el documento fue clasificado en dicha categoría, incluyendo referencias semánticas relevantes.
- `votos`: lista de resultados parciales por fragmento (*chunk*) del documento, donde cada elemento incluye:
  - `categoria`: categoría propuesta para el fragmento.
  - `confianza`: nivel de confianza asignado por el modelo para ese fragmento.
  - `evidencia`: extractos textuales utilizados como soporte de la decisión.

Este formato permite auditoría, validación y reutilización posterior.

---

## 13. Evidencia de ejecución

La solución permite generar evidencia verificable mediante:

- Ejecución directa desde CLI
- Resultados en formato JSON
- Documentos PDF de ejemplo incluidos en el proyecto descargados de internet con acceso publico

---

## 14. Limitaciones conocidas

- No se incluye OCR para documentos PDF escaneados
- El chunking se basa en caracteres y no en tokens
- La clasificación depende de la calidad del texto extraído

---

## 15. Posibles mejoras

- Integración con OCR (Azure Document Intelligence)
- Segmentación basada en tokens
- Persistencia de resultados en base de datos
- Integración con Azure Key Vault
- Exposición del clasificador mediante una API REST

---

## 16. Autor

Héctor Andrés Pulido Mier  
Prueba Técnica – Desarrollo de Proyecto de IA