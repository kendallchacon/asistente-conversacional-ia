# Asistente Conversacional Inteligente con Memoria Contextual

Aplicación web desarrollada con Streamlit que funciona como una IA conversacional generativa en español. El proyecto integra normalización estructural con NLTK, generación sintética con un modelo Transformer de Hugging Face y memoria contextual basada en el historial de conversación.

Este proyecto no usa respuestas estáticas, menús de opciones ni reglas `if/else` para contestar. Las respuestas son generadas por el modelo `Qwen/Qwen2.5-0.5B-Instruct`.

## Requisitos académicos cubiertos

- Normalización estructural: limpieza, minúsculas, tokenización, eliminación de stopwords y reducción morfológica con NLTK.
- Generación sintética: uso de un modelo Transformer instructivo desde Hugging Face.
- Memoria contextual: el historial reciente se incorpora al prompt para resolver referencias como "él", "ella", "eso" o "lo anterior".
- Interfaz visual: aplicación limpia y minimalista con `st.chat_message`, `st.chat_input` y sidebar informativo.

## Tecnologías usadas

- Python
- Streamlit
- Transformers
- Torch
- NLTK
- Qwen/Qwen2.5-0.5B-Instruct

## Estructura del repositorio

```text
asistente-conversacional-ia/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── model_loader.py
│   ├── preprocessing.py
│   ├── memory.py
│   └── prompts.py
├── docs/
│   ├── arquitectura.md
│   ├── defensa_teorica.md
│   └── guion_video.md
└── examples/
    └── pruebas_contexto.md
```

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
streamlit run app.py
```

La primera ejecución puede tardar porque Hugging Face debe descargar el modelo. Después de la descarga inicial, el modelo queda en caché local y Streamlit evita recargarlo en cada mensaje mediante `st.cache_resource`.

## Ejemplo de prueba de memoria contextual

Usuario: Mi profesor se llama Carlos y enseña inteligencia artificial.

Usuario: ¿Qué materia enseña él?

Respuesta esperada: el asistente debe usar el historial y responder que Carlos enseña inteligencia artificial.

## Nota importante

El asistente usa un modelo Transformer de Hugging Face para generar respuestas. La lógica del proyecto coordina preprocesamiento, memoria y generación, pero no contiene una lista de respuestas predefinidas para simular conversación.
