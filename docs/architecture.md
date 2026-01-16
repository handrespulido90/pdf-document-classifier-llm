# Arquitectura de la solución

## 1. Objetivo

Documentar la arquitectura lógica y física de la solución de clasificación automática de documentos PDF mediante LLM, incluyendo:

- Flujo de procesamiento extremo a extremo
- Componentes principales del proyecto (módulos)
- Interacción con Azure OpenAI
- Estrategia de manejo de documentos largos (chunking)

---

## 2. Arquitectura lógica (flujo de procesamiento)

El sistema procesa un documento PDF con los siguientes pasos:

1. Ingesta del archivo desde CLI (`python main.py --file <ruta.pdf>`)
2. Extracción de texto (PyMuPDF)
3. Limpieza y normalización del texto
4. Segmentación por chunks con solapamiento
5. Inferencia por chunk usando Azure OpenAI (salida estructurada en JSON)
6. Agregación de resultados parciales (votación) para decidir `categoria_final` y `confianza_final`
7. Generación de `justificacion` consolidada
8. Persistencia del resultado en `outputs/results.jsonl` (una línea JSON por documento)

### Diagrama de flujo (lógico)

<img src="Flujo.png" alt="Diagrama de flujo (lógico)" width="200"/>

## 3. Componentes del sistema (vista por módulos)

El proyecto está organizado por responsabilidades:

- main.py: punto de entrada, parsea argumentos CLI, orquesta el flujo y gestiona salida.
- src/pdf_reader.py: extracción de texto desde PDF.
- src/text_prep.py: limpieza básica (normalización, espacios, caracteres).
- src/chunking.py: estrategia de segmentación para documentos largos (max_chars, overlap).
- src/prompts.py: prompt estructurado, definición de categorías y formato esperado.
- src/classifier.py: integración con Azure OpenAI y parseo de respuesta en JSON.

### Diagrama de componentes

![Diagrama de componentes](Componentes.png)

## 4. Arquitectura física (local + Azure)

La solución se ejecuta localmente (entorno Python) y consume un servicio gestionado (Azure OpenAI).

- Entorno de ejecución: computador local (Linux/Windows) con Python y dependencias.
- Servicio externo: Azure OpenAI (endpoint + deployment).
- Configuración segura: variables de entorno mediante .env (no se exponen credenciales en código).

### Diagrama físico (despliegue)

![Diagrama físico (despliegue)](Fisico.png)

## 5. Secuencia de interacción con el LLM (por chunk)

La clasificación se realiza por fragmento (chunk). Cada chunk genera un voto con:

- categoria
- confianza
- evidencia

Luego se consolida el resultado final por agregación.

### Diagrama de secuencia

![Diagrama de secuencia](Secuencia.png)