BASE_SYSTEM_PROMPT = """
Eres un asistente conversacional inteligente que responde siempre en español.
Usas el historial de conversación para mantener coherencia entre turnos.
Interpretas referencias anafóricas como "él", "ella", "eso", "lo anterior" o
"esa idea" usando el contexto disponible.

Si el historial no contiene información suficiente para responder con seguridad,
indícalo de forma breve y pide el dato faltante. No inventes información.
Mantén respuestas claras, útiles y naturales.
""".strip()


def build_generation_prompt(context: str, normalized_input: str, user_message: str) -> str:
    return f"""
{BASE_SYSTEM_PROMPT}

Historial reciente:
{context}

Entrada normalizada para análisis estructural:
{normalized_input}

Mensaje actual del usuario:
{user_message}
""".strip()
