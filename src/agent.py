import torch

from src.memory import Message, add_message, build_context
from src.model_loader import load_model
from src.preprocessing import normalize_text
from src.prompts import BASE_SYSTEM_PROMPT, build_generation_prompt


def _format_messages(context: str, normalized_input: str, user_message: str) -> list[dict[str, str]]:
    prompt = build_generation_prompt(context, normalized_input, user_message)
    prompt += """

Instrucción final:
Responde únicamente al mensaje actual. Usa el historial reciente como fuente de
contexto cuando la pregunta dependa de una referencia anterior. Si el historial
contiene el dato solicitado, responde con ese dato de forma directa.
""".strip()
    return [
        {"role": "system", "content": BASE_SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]


def _generate_text(messages: list[dict[str, str]]) -> str:
    tokenizer, model = load_model()

    if hasattr(tokenizer, "apply_chat_template"):
        prompt = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
    else:
        prompt = "\n".join(f"{item['role']}: {item['content']}" for item in messages)

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=1024,
    )
    inputs = {key: value.to(model.device) for key, value in inputs.items()}

    with torch.no_grad():
        output_ids = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs.get("attention_mask"),
            max_new_tokens=160,
            temperature=0.3,
            top_p=0.9,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id,
        )

    generated_ids = output_ids[0][inputs["input_ids"].shape[-1] :]
    return tokenizer.decode(generated_ids, skip_special_tokens=True).strip()


def generate_assistant_reply(user_message: str, history: list[Message]) -> str:
    normalized_input = normalize_text(user_message)
    context = build_context(history)
    messages = _format_messages(context, normalized_input, user_message)

    add_message(history, "user", user_message)

    try:
        assistant_reply = _generate_text(messages)
    except RuntimeError as exc:
        assistant_reply = str(exc)
    except Exception as exc:
        assistant_reply = f"Ocurrió un error al generar la respuesta: {exc}"

    if not assistant_reply:
        assistant_reply = "No pude generar una respuesta completa. Intenta reformular tu mensaje."

    add_message(history, "assistant", assistant_reply)
    return assistant_reply
