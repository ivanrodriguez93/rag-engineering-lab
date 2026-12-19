import httpx

async def generate_response(prompt: str) -> str:
    # async with -> Python se encarga de abrir el cliente y garantizar su cierre al salir del bloque, incluso si se produce una excepción.
    async with httpx.AsyncClient() as client:
        payload = {
            "model": "qwen3:8b",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "think": False
        }

        response = await client.post(
            "http://localhost:11434/api/chat",
            json=payload,
            timeout=60.0
        )

        # raise_for_status() -> retorna la respuesta, o una excepcion si el http code no es 2xx
        data = response.raise_for_status().json()

        return data["message"]["content"]