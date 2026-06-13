from typing import Dict, List

import streamlit as st


Message = Dict[str, str]


def initialize_history() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []


def clear_history() -> None:
    st.session_state.messages = []


def add_message(history: List[Message], role: str, content: str) -> None:
    history.append({"role": role, "content": content})


def build_context(history: List[Message], max_messages: int = 8) -> str:
    recent_messages = history[-max_messages:]
    if not recent_messages:
        return "No hay historial previo."

    lines = []
    for message in recent_messages:
        role = "Usuario" if message["role"] == "user" else "Asistente"
        lines.append(f"{role}: {message['content']}")

    return "\n".join(lines)
