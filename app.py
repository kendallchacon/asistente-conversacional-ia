import streamlit as st

from src.agent import generate_assistant_reply
from src.memory import clear_history, initialize_history
from src.model_loader import MODEL_NAME


st.set_page_config(
    page_title="Asistente Conversacional IA",
    page_icon=":robot_face:",
    layout="centered",
)

st.markdown(
    """
    <style>
    .main .block-container {
        max-width: 860px;
        padding-top: 2rem;
    }
    [data-testid="stSidebar"] {
        background-color: var(--background-color);
        border-right: 1px solid rgba(128, 128, 128, 0.22);
    }
    [data-testid="stSidebar"] * {
        color: var(--text-color);
    }
    [data-testid="stSidebar"] code {
        background-color: rgba(128, 128, 128, 0.16);
        color: var(--text-color);
        border-radius: 4px;
        padding: 0.1rem 0.25rem;
    }
    [data-testid="stSidebar"] .stButton > button {
        background-color: var(--primary-color);
        color: #ffffff;
        border: 1px solid var(--primary-color);
        border-radius: 6px;
        font-weight: 600;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        filter: brightness(0.95);
        border-color: var(--primary-color);
        color: #ffffff;
    }
    .stChatMessage {
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

initialize_history()

with st.sidebar:
    st.title("Configuración")
    st.markdown(f"**Modelo:** `{MODEL_NAME}`")
    st.markdown("**Preprocesamiento:** NLTK, limpieza, tokenización y stopwords.")
    st.markdown("**Memoria contextual:** historial en `st.session_state`.")
    st.markdown("**Librerías:** Streamlit, Transformers, Torch y NLTK.")

    if st.button("Limpiar conversación", use_container_width=True):
        clear_history()
        st.rerun()

st.title("Asistente Conversacional Inteligente")
st.caption("IA generativa con memoria contextual y normalización estructural.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input("Escribe tu mensaje...")

if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        with st.spinner("Generando respuesta..."):
            response = generate_assistant_reply(user_message, st.session_state.messages)
            st.markdown(response)
