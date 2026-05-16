from src.analyze import analyze_look

# Flask
from flask import request
from flask_restx import Namespace, Resource

api = Namespace("analize", "Rotas destinadas para analisar as respostas dos clientes")

@api.route("")
class AnalizeResource(Resource):
    def post(self):

        data = request.get_json()
        data_analyzed, status_code = analyze_look(data)
        return data_analyzed, status_code