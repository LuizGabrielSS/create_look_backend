from clients.configs import configs
from clients.ia import llm

from components.logger import logger
from components.timer import timer
from components.secrets import get_secret

from huggingface_hub import InferenceClient
import json
from flask import Flask, send_file
from io import BytesIO


@timer("Generate image")
def generate_look(description:str) -> bytes:

    with open(configs["to_optimize"]["prompt_template"]) as f:

        prompt_template = f.read()

    prompt_template = prompt_template.replace("{{LOOK_JSON}}", description)

    try:

        response = llm.chat.completions.create(
            model=configs["models"]["optimize"],
            response_format={"type": "json_object"},
            messages=[
                    {
                        "role": "system",
                        "content": prompt_template
                    }
                ]
            )

        prompt = response.choices[0].message.content

        data = json.loads(prompt)

    except Exception as e:

        logger.error(f"Erro ao gerar descrição otimizada: {e}")

        return None, 500
    
    try:

        hf_client = InferenceClient(
            api_key=get_secret("hugging_key")
        )

        image = hf_client.text_to_image(
            prompt,
            model=configs["models"]["create_image"]
        )

        buffer = BytesIO()
        image.save(buffer, format="PNG")
        buffer.seek(0)

        return send_file(
            buffer,
            mimetype="image/png"
        )
    
    except Exception as e:

        logger.error(f"Erro ao gerar imagem: {e}")

        return None, 500