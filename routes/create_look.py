from src.generate_look import generate_look

# Flask
from flask import request
from flask_restx import Namespace, Resource

api = Namespace("look", "Rotas destinadas para analisar as respostas dos clientes")

@api.route("")
class AnalizeResource(Resource):
    def post(self):

        data = request.get_json()
        description = data.get("description")
        data_analyzed, status_code = generate_look(description)
        return data_analyzed, status_code