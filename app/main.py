import os
import json
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from fastapi import FastAPI

from google import genai
from google.genai import types

from app.models import TentativaFoco, RespostaLeao

caminho_env = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=caminho_env)

chave_api = os.getenv("GEMINI_API_KEY")

if not chave_api:
    raise ValueError("ERRO GURIA DO CÉU: O Python não achou a chave GEMINI_API_KEY. Confere se o .env está na pasta certa!")

client = genai.Client(api_key=chave_api)

app = FastAPI(
    title="Leão de Chácara API - Anti-Rabbit Hole",
    description="O segurança da tua atenção. Tira o zóio do Google e foca no serviço!"
)

COFRE_FILE = "app/cofre.json"

if not os.path.exists(COFRE_FILE):
    with open(COFRE_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)

def salvar_no_cofre(curiosidade: str):
    with open(COFRE_FILE, "r", encoding="utf-8") as f:
        cofre = json.load(f)
    
    cofre.append({
        "data_hora": datetime.now().isoformat(),
        "pensamento_trancado": curiosidade
    })
    
    with open(COFRE_FILE, "w", encoding="utf-8") as f:
        json.dump(cofre, f, indent=4, ensure_ascii=False)

@app.post("/julgar", response_model=RespostaLeao)
def julgar_pensamento(tentativa: TentativaFoco):
    
    prompt = f"""
    Você é um "Leão de Chácara" (um segurança de balada linha-dura, mas super gente boa) protegendo o foco de uma programadora com TDAH.
    Ela está trabalhando e teve um pensamento intrusivo. 
    
    META OFICIAL DELA NO MOMENTO: "{tentativa.meta_oficial}"
    CURIOSIDADE QUE ELA QUER PESQUISAR AGORA: "{tentativa.curiosidade_intrusiva}"
    
    Sua missão: julgue de forma implacável se essa curiosidade é estritamente necessária para ela concluir a meta oficial.
    - Se a curiosidade for genuinamente útil para a meta: libere (liberado: true).
    - Se for uma distração aleatória: NEGUE (liberado: false). 
    
    Ao negar, dê uma bronca sarcástica e bem-humorada. USE GÍRIAS PARANAENSES na bronca (como "guria", "capaz", "jaguara", "sossega o facho", "se acalme", "djanho", "largue mão"). Seja breve!

    Responda ESTRITAMENTE em formato JSON com as chaves:
    "liberado" (boolean)
    "veredito" (string)
    """

    resposta_ia = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        )
    )

    resultado = json.loads(resposta_ia.text)
    
    liberado = resultado.get("liberado", False)
    veredito = resultado.get("veredito", "Sem tempo pra historinha, guria. Volta pro código!")

    if liberado:
        return RespostaLeao(
            liberado=True,
            veredito=veredito
        )
    else:
        salvar_no_cofre(tentativa.curiosidade_intrusiva)
        return RespostaLeao(
            liberado=False,
            veredito=veredito,
            status_cofre="Trancado no cofre.json. Abertura: Sábado às 10:00"
        )