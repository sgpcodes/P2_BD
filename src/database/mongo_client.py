# ...existing code...
"""
Cliente MongoDB (motor async).
-----------------
Responsabilidades:
- Ler variáveis de ambiente
- Inicializar AsyncIOMotorClient singleton
- Fornecer get_db() para uso em outros módulos
-----------------
Uso:
from src.database.mongo_client import get_db
db = get_db()
await db["corridas"].find_one({...})
"""
import os
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017")
MONGO_DB = os.getenv("MONGO_DB", "transflow")

# -----------------
# Cliente singleton
# -----------------
_client: AsyncIOMotorClient | None = None

def get_client() -> AsyncIOMotorClient:
    """
    Retorna o cliente AsyncIOMotorClient singleton.
    -----------------
    Cria na primeira chamada usando MONGO_URI.
    """
    global _client
    if _client is None:
        _client = AsyncIOMotorClient(MONGO_URI)
    return _client

def get_db():
    """
    Retorna a instância do banco (AsyncIOMotorDatabase).
    -----------------
    Use para operações assíncronas com motor.
    """
    return get_client()[MONGO_DB]
# ...existing code...
