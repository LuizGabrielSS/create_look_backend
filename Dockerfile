FROM python:3.13-slim

# Definindo o local padrão para os arquivos dentro do docker
WORKDIR /app

# Instalando todas as libs necessarias
COPY requirements.txt requirements.txt
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

RUN echo "Buscando as secrets"

ENV jwt_secret_key=${JWT_SECRET_KEY}

ENV hugging_key=${hugging_key}

RUN echo "Secrets recuparadas com sucesso"

# Copiando todos os arquivos para o local padrão
COPY . .

# Expondo a porta 3000
EXPOSE 3000

# Executando o codigo
CMD ["python", "app.py"]