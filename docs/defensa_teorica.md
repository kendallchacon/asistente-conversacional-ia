# Defensa teórica

## Qué es un Transformer

Un Transformer es una arquitectura de redes neuronales diseñada para procesar secuencias de texto. A diferencia de modelos antiguos que analizaban las palabras de forma estrictamente secuencial, el Transformer puede relacionar distintas partes de una oración al mismo tiempo.

En este proyecto se usa un modelo Transformer instructivo de Hugging Face para generar respuestas en lenguaje natural.

## Qué es el mecanismo de atención

La atención es el mecanismo que permite al modelo asignar importancia a diferentes palabras o fragmentos del texto. Por ejemplo, si el usuario dice "Carlos enseña inteligencia artificial" y luego pregunta "¿Qué enseña él?", el modelo puede usar la atención sobre el historial para relacionar "él" con "Carlos".

## Chatbot tradicional vs conversational AI

Un chatbot tradicional suele depender de reglas, menús, palabras clave o respuestas predefinidas. Si el usuario escribe algo fuera de esas reglas, el sistema puede fallar fácilmente.

Una conversational AI generativa usa modelos de lenguaje para producir respuestas nuevas según el contexto. No se limita a seleccionar una frase fija, sino que genera texto a partir de lo que el usuario escribe y de la memoria disponible.

## Por qué este proyecto no depende de if/else

El código no contiene condiciones para decidir respuestas conversacionales como "si el usuario pregunta X, responder Y". Las condiciones existentes se usan para tareas técnicas, por ejemplo manejar errores, verificar recursos o inicializar el historial.

La respuesta final se genera con el modelo Transformer `Qwen/Qwen2.5-0.5B-Instruct`.

## Cómo el historial permite mantener contexto

Cada mensaje del usuario y cada respuesta del asistente se guardan en memoria de sesión. Antes de llamar al modelo, el agente toma los últimos mensajes y los incluye en el prompt.

Gracias a esto, el modelo puede resolver preguntas que dependen de información anterior, como:

- "¿Qué materia enseña él?"
- "Explícame eso de otra forma."
- "Resume lo anterior."

La memoria contextual permite que la conversación no sea tratada como mensajes aislados.
