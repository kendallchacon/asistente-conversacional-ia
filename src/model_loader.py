from typing import Tuple

import streamlit as st
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"


@st.cache_resource(show_spinner=False)
def load_model() -> Tuple[AutoTokenizer, AutoModelForCausalLM]:
    try:
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            device_map="auto" if torch.cuda.is_available() else None,
        )
        model.eval()
        return tokenizer, model
    except Exception as exc:
        raise RuntimeError(f"No se pudo cargar el modelo {MODEL_NAME}: {exc}") from exc
