# main.py
import argparse
import json
from pathlib import Path
from dotenv import load_dotenv

from src.pdf_reader import extract_text_from_pdf
from src.text_prep import clean_text
from src.chunking import chunk_text
from src.classifier_llm_client import classify_text_chunks


def parse_args():
    parser = argparse.ArgumentParser(
        description="Clasificador de documentos PDF usando LLM (Híbrido: local + Azure OpenAI)"
    )
    parser.add_argument(
        "--file",
        required=True,
        help="Ruta del archivo PDF a clasificar (ej: data/samples/ejemplo.pdf)",
    )
    parser.add_argument(
        "--out",
        default="outputs/results.jsonl",
        help="Ruta del archivo de salida en formato JSONL",
    )
    parser.add_argument(
        "--max_chars",
        type=int,
        default=3500,
        help="Tamaño máximo de cada chunk de texto",
    )
    parser.add_argument(
        "--overlap",
        type=int,
        default=200,
        help="Solape entre chunks para no perder contexto",
    )
    return parser.parse_args()


def main():
    # Carga variables de entorno desde .env
    load_dotenv()

    args = parse_args()

    pdf_path = Path(args.file)
    if not pdf_path.exists():
        raise SystemExit(f"No existe el archivo: {pdf_path}")
    if pdf_path.suffix.lower() != ".pdf":
        raise SystemExit("El archivo proporcionado no es un PDF.")

    # 1) Extraer texto del PDF
    raw_text = extract_text_from_pdf(pdf_path)

    if not raw_text.strip():
        raise SystemExit("No se pudo extraer texto del PDF")

    # 2) Preprocesamiento
    text = clean_text(raw_text)

    # 3) Chunking (manejo de documentos largos)
    chunks = chunk_text(text, max_chars=args.max_chars, overlap=args.overlap)

    # 4) Clasificación con LLM (Azure OpenAI)
    result = classify_text_chunks(chunks)

    # 5) Guardar salida en JSONL
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with open(out_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(result.model_dump(), ensure_ascii=False) + "\n")

    # 6) Mostrar resultado en consola 
    print("Clasificación completada:")
    print(json.dumps(result.model_dump(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
