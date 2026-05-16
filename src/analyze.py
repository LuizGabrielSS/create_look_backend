from clients.configs import configs
from clients.ia import llm

from components.logger import logger
from components.timer import timer

import json

@timer("Analyze Look options")
def analyze_look(data:dict) -> dict:

    with open(configs["to_analyze"]["prompt_template"]) as f:
        prompt_template = f.read()

    for key in configs["to_analyze"]["items"]:

        if key in data and data[key] is not None and len(str(data[key]).replace(" ", "")) > 0:

            prompt_template = prompt_template.replace("{{" + key + "}}", str(data.get(key, "")))

        else:

            prompt_template = prompt_template.replace("{{" + key + "}}", "Não informado pelo usuario")

    try:

        response = llm.chat.completions.create(
            model=configs["models"]["analyze"],
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": prompt_template
                }
            ]
        )

        result = response.choices[0].message.content

        data = json.loads(result)

        logger.debug("Look analisado com sucesso!")

        return data, 200

    except Exception as e:

        logger.error(f"Erro ao analisar look: {e}")

        return "Erro ao analisar look", 500