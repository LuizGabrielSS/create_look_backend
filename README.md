# Atelier — Backend

API do **Atelier**, assistente de IA especializado em moda que ajuda o usuário a montar o look ideal para eventos ou para o dia a dia, levando em conta cores, ocasião, estilo, nível de formalidade, peças que ele já possui e a imagem que quer transmitir — ou como quer se sentir.

> Frontend: [github.com/LuizGabrielSS/atelier](https://github.com/LuizGabrielSS/atelier) · Demo: [atelier-38f6.onrender.com](https://atelier-38f6.onrender.com)

## Como funciona

1. O frontend envia as preferências do usuário (ocasião, estilo, cores favoritas, cores a evitar, formalidade e peças já possuídas).
2. A API monta um prompt de *stylist pessoal* e consulta um LLM, que retorna uma lista estruturada de looks completos: peças, calçado, acessórios, paleta de cores e justificativas.
3. Para visualizar um look, a API otimiza a descrição em um prompt de imagem e gera a foto do look com um modelo de difusão, devolvendo o arquivo de imagem.

Os modelos são acessados via [Hugging Face](https://huggingface.co) (router compatível com a API da OpenAI para os LLMs e Inference API para a imagem):

| Etapa | Modelo |
|---|---|
| Análise e recomendação de looks | `google/gemma-3-27b-it` |
| Otimização do prompt de imagem | `Qwen/Qwen2.5-VL-72B-Instruct` |
| Geração da imagem do look | `black-forest-labs/FLUX.1-dev` |

Os modelos e templates de prompt são configuráveis em `settings.yaml` e `models/`.

## Stack

- **Python 3.13** + **Flask** + **Flask-RESTX** (documentação Swagger em `/doc`)
- **Flask-JWT-Extended** e **Flask-CORS**
- **OpenAI SDK** (apontando para o router do Hugging Face) e **huggingface_hub**
- **Docker** para empacotamento e deploy (Render)

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| `GET/POST/PUT/DELETE/PATCH` | `/healthy` | Health check da API |
| `POST` | `/analize` | Recebe as preferências e retorna os looks recomendados em JSON |
| `POST` | `/look` | Recebe a descrição de um look e retorna a imagem gerada |

### `POST /analize`

```json
{
  "OCCASION": "Jantar com amigos",
  "STYLE": "Smart casual",
  "FAVORITE_COLORS": "azul, branco",
  "AVOID_COLORS": "vermelho",
  "FORMALITY": "50",
  "OWNED_PIECES": "camisa branca, tênis branco"
}
```

Resposta: JSON com a lista de looks (nome, estilo, ocasião, peças com tipo/descrição/cor/motivo, calçado, acessórios, paleta, nível de formalidade e observações).

### `POST /look`

```json
{ "description": "<look em JSON ou descrição textual>" }
```

Resposta: arquivo de imagem do look gerado.

## Como rodar

### Pré-requisitos

- Python 3.13+ (ou Docker)
- Token do Hugging Face com acesso aos modelos acima

### Variáveis de ambiente

| Variável | Descrição |
|---|---|
| `jwt_secret_key` | Chave secreta para assinatura dos tokens JWT |
| `hugging_key` | Token de acesso ao Hugging Face |

As secrets também podem ser colocadas em arquivos dentro de uma pasta `private/` (um arquivo por secret, nomeado como a variável).

### Local

```bash
pip install -r requirements.txt
python app.py
```

A API sobe em `http://localhost:3000` e a documentação Swagger fica em `http://localhost:3000/doc`.

### Docker

```bash
docker build -t atelier-backend .
docker run -p 3000:3000 -e jwt_secret_key=<sua-chave> -e hugging_key=<seu-token> atelier-backend
```

## Estrutura do projeto

```
├── app.py               # Criação da aplicação Flask e registro das rotas
├── settings.yaml        # Modelos de IA e templates de prompt
├── routes/              # Endpoints (healthy, analize, look)
├── src/                 # Regras de negócio (análise e geração de imagem)
├── clients/             # Configurações e cliente de IA
├── components/          # Logger, secrets e timer
└── models/              # Templates de prompt (analyze / optimize)
```

## Autor

**Luiz Gabriel Da Silva Samuel** — [GitHub](https://github.com/LuizGabrielSS) · [LinkedIn](https://www.linkedin.com/in/luiz-gabriel-da-silva-samuel)
