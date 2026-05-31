from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status

from .models import precos
from .serializers import PrecosSerializer
from drf_spectacular.utils import extend_schema

import requests
import json

from datetime import datetime


url = "https://testedefensoriapr.pythonanywhere.com/precos"


@extend_schema(
    summary="Lista os preços",
    description="Consulta a API externa de uma loja de tapetes e retorna os preços atualizados em tempo real."
)
@api_view(['GET'])
def listarPrecos(request: Request) -> Response:
    data_atual: str = datetime.now().strftime('%d/%m/%Y')
    try:
        resposta: requests.Response = requests.get(url, timeout=10)
        if resposta.status_code == 200:
            dados: dict = {"data_consulta": data_atual,"precos": resposta.json()}
            serializer: PrecosSerializer = PrecosSerializer(data=dados)
            if serializer.is_valid():
                return Response(serializer.data)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST) # bad request
        return Response({"erro": "Erro na API externa da defensoria"},status=resposta.status_code) # culpa da api
    except requests.exceptions.RequestException as e: # erro de conexão do timeout
        return Response({"erro": str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR) #culpa do meu codigo