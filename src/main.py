  # FastAPI principal (rotas e endpoints)
#__________________________________________# ...existing code...
"""
FastAPI principal com endpoints mínimos exigidos pelo trabalho.
-----------------
Endpoints:
- POST /corridas -> cadastra nova corrida e publica evento
- GET /corridas -> lista corridas (limit 1000)
- GET /corridas/{forma_pagamento} -> filtra por forma_pagamento
- GET /saldo/{motorista} -> retorna saldo atual do motorista (Redis)
-----------------
Notas:
- O consumer realiza o processamento assíncrono (atualiza saldo e upsert no Mongo).
- Esta aplicação insere um documento inicial e publica evento para processamento.
"""
import os
from typing import List

from fastapi import FastAPI
import uvicorn

from src.database.mongo_client import get_db
from src.database.redis_cliente import get_saldo
from src.models.corrida_model import Corrida
from src.producer import publish_corrida

app = FastAPI(title="TransFlow - API")

# -----------------
# POST /corridas
# -----------------
@app.post("/corridas", status_code=201)
async def criar_corrida(corrida: Corrida):
    """
    Recebe uma corrida, armazena (upsert) e publica evento 'corrida_finalizada'.
    O consumer fará o processamento real (saldo + confirmação no Mongo).
    """
    doc = corrida.to_mongo()
    db = get_db()
    # Inserção inicial/atualização imediata (consumer fará o mesmo ao processar)
    await db["corridas"].update_one({"id_corrida": doc["id_corrida"]}, {"$set": doc}, upsert=True)
    # Publica evento para processamento assíncrono
    await publish_corrida(doc)
    return {"ok": True, "id_corrida": doc["id_corrida"]}

# -----------------
# GET /corridas
# -----------------
@app.get("/corridas", response_model=List[Corrida])
async def listar_corridas():
    """
    Lista até 1000 corridas do MongoDB.
    """
    db = get_db()
    docs = await db["corridas"].find().to_list(length=1000)
    return docs

# -----------------
# GET /corridas/{forma_pagamento}
# -----------------
@app.get("/corridas/{forma_pagamento}", response_model=List[Corrida])
async def filtrar_corridas(forma_pagamento: str):
    """
    Filtra corridas por forma_pagamento.
    """
    db = get_db()
    docs = await db["corridas"].find({"forma_pagamento": forma_pagamento}).to_list(length=1000)
    return docs

# -----------------
# GET /saldo/{motorista}
# -----------------
@app.get("/saldo/{motorista}")
async def ver_saldo(motorista: str):
    """
    Retorna o saldo atual do motorista (lê do Redis).
    """
    saldo = await get_saldo(motorista.lower())
    return {"motorista": motorista, "saldo": saldo}

# --------------------------------------------------------------------------------
# Entrypoint (útil para desenvolvimento local)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=int(os.getenv("PORT", "8000")), reload=False)
