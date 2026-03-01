conversation_memory: dict[str, list[str]] = {}

MAX_MESSAGES = 6  # puedes ajustar luego (4–10 suele ir bien)

def generate_text(user_id: str, prompt: str, mode: str = "neutral") -> dict:
    if user_id not in conversation_memory:
        conversation_memory[user_id] = []

    history = conversation_memory[user_id]

    # Añadimos el mensaje del usuario
    history.append(f"Usuario: {prompt}")

    # Limitamos memoria
    history = history[-MAX_MESSAGES:]
    conversation_memory[user_id] = history

    # Mock de respuesta (luego OpenAI)
    if len(history) > 1:
        response_text = f"Claro que me acuerdo de ti 😊 antes me dijiste: {history[-2].replace('Usuario: ', '')}"
    else:
        response_text = f"Me encanta cómo hablas 😏 cuéntame más"

    # Guardamos respuesta del modelo
    history.append(f"Asistente: {response_text}")

    # Volvemos a limitar por si acaso
    conversation_memory[user_id] = history[-MAX_MESSAGES:]

    return {
        "input": prompt,
        "output": response_text,
        "provider": "mock+memory"
    }









