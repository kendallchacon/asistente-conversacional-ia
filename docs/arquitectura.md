# Arquitectura del proyecto

El sistema se organiza en tres etapas principales: normalización estructural, generación sintética y memoria contextual.

## 1. Normalización estructural

El módulo `src/preprocessing.py` recibe el texto del usuario y aplica operaciones básicas de procesamiento de lenguaje natural con NLTK:

- limpieza de caracteres innecesarios;
- conversión a minúsculas;
- tokenización;
- eliminación de stopwords;
- reducción morfológica con `SnowballStemmer` para español.

Esta etapa no genera la respuesta final. Su función es producir una versión estructurada de la entrada para mostrar que el sistema incorpora procesamiento lingüístico previo.

## 2. Generación sintética

El módulo `src/model_loader.py` carga el tokenizer y el modelo `Qwen/Qwen2.5-0.5B-Instruct` desde Hugging Face. El módulo `src/agent.py` envía el prompt al modelo Transformer y recibe una respuesta generada.

El modelo no selecciona respuestas de una lista cerrada. Produce texto nuevo a partir del mensaje actual, el prompt base y el historial reciente.

## 3. Memoria contextual

El módulo `src/memory.py` maneja el historial de conversación en sesión. No se usa base de datos. La memoria vive en `st.session_state` mientras la aplicación está abierta.

El historial reciente se agrega al prompt para que el modelo pueda interpretar referencias como "él", "ella", "eso", "lo anterior" o "esa idea".

## Flujo general

```text
Usuario → Streamlit → Preprocesamiento → Memoria contextual → Modelo Transformer → Respuesta → Historial
```

1. El usuario escribe un mensaje en `st.chat_input`.
2. Streamlit envía el mensaje al agente.
3. El agente normaliza la entrada con NLTK.
4. El agente construye el contexto con los últimos mensajes.
5. El modelo Transformer genera una respuesta.
6. La respuesta se muestra en la interfaz.
7. El turno del usuario y la respuesta del asistente se guardan en el historial.
