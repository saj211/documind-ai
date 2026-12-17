import requests
OLLAMA_URL =  "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:1.5b"

def generate_answer(messages: list[dict[str, str]]) -> str:
        if not messages: 
            raise ValueError("messages cannot be empty")
        
        payload={
               "model": MODEL_NAME,
                   "messages": messages,
                   "stream": False,
                   "options": {
                       "num_ctx": 2048
                   },
                   
                   }

        try:
            response= requests.post(OLLAMA_URL, json=payload, timeout=120)

            response.raise_for_status()
        
        except requests.exceptions.ConnectionError:
            raise RuntimeError("Cannot connect to Ollama")

        except requests.exceptions.Timeout:
            raise RuntimeError("LLM request timed out")

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(f"Ollama API error: {error}")

        try:   
            data = response.json()
            answer = data["message"]["content"]

        except (ValueError, KeyError, TypeError) as error:
            raise RuntimeError("Invalid response from Ollama") from error

        if not isinstance(answer, str) or not answer.strip():
            raise RuntimeError("Ollama returned an empty answer")

        return answer


messages = [
                {
                        "role": "user",
                        "content": "explain python function in two sentences"
                }
        ]

print(generate_answer(messages))
     

