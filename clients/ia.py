from clients.configs import configs

from components.secrets import get_secret

from openai import OpenAI

llm = OpenAI(
    base_url=configs["hugging_face"]["base_url"],
    api_key=get_secret("hugging_key"),
)