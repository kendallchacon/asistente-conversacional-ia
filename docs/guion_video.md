# Guion para video demostrativo

## 1. Introducción

Hola, mi nombre es [nombre del estudiante] y voy a presentar el proyecto "Asistente Conversacional Inteligente con Memoria Contextual".

El objetivo es construir una aplicación web con Streamlit que funcione como una IA conversacional generativa, usando normalización estructural, un modelo Transformer de Hugging Face y memoria contextual.

## 2. Arquitectura

La arquitectura sigue este flujo:

Usuario → Streamlit → Preprocesamiento → Memoria contextual → Modelo Transformer → Respuesta → Historial.

Streamlit se encarga de la interfaz. El agente coordina el procesamiento del mensaje, la construcción del contexto y la llamada al modelo generativo.

## 3. Preprocesamiento

El preprocesamiento está implementado en `src/preprocessing.py` con NLTK. Primero se limpia el texto, luego se convierte a minúsculas, se tokeniza, se eliminan stopwords y se aplica una reducción morfológica para español.

Esta etapa representa la normalización estructural solicitada en la tarea.

## 4. Modelo Transformer

El proyecto usa `Qwen/Qwen2.5-0.5B-Instruct`, un modelo liviano disponible en Hugging Face. El modelo se carga con Transformers y Torch.

Las respuestas no están escritas previamente en el código. El modelo genera texto a partir del mensaje del usuario, el prompt base y el historial de conversación.

## 5. Memoria contextual

La memoria contextual se guarda en `st.session_state`. Cada turno del usuario y del asistente queda registrado durante la sesión.

Antes de generar una respuesta, el sistema toma los últimos mensajes y los incluye como contexto. Esto permite resolver referencias como "él", "ella", "eso" o "lo anterior".

## 6. Demostración

Primero escribo:

Usuario: "Mi profesor se llama Carlos y enseña inteligencia artificial."

Luego escribo:

Usuario: "¿Qué materia enseña él?"

El asistente debe responder que Carlos enseña inteligencia artificial, porque usa el historial para interpretar que "él" se refiere a Carlos.

## 7. Cierre

En conclusión, el proyecto cumple con los requisitos principales: interfaz web en Streamlit, normalización estructural con NLTK, generación con un Transformer de Hugging Face y memoria contextual usando el historial de conversación.

Recordatorio: el rostro del estudiante debe aparecer durante toda la explicación y demostración del video.
