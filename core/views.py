import asyncio
from django.http import HttpResponse


async def async_home(request):
    await fetch_data()
    return HttpResponse("Async view respondeu com sucesso!")


async def fetch_data():
    print("Iniciando operação assíncrona...")
    await asyncio.sleep(1)
    print("Operação assíncrona concluída!")
