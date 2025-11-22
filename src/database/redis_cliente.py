  # Conexão com Redis# ...existing code...
"""
Cliente Redis assíncrono.
-----------------
Responsabilidades:
- Fornecer conexão redis.asyncio singleton
- Função get_saldo(motorista) para ler saldo
- Função incrementar_saldo(motorista, valor) usa INCRBYFLOAT (atomic)
-----------------
Chave usada: saldo:{motorista}
"""
import os
from typing import Optional
import redis.asyncio as aioredis

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

# -----------------
# Cliente singleton
# -----------------
_redis_client: Optional[aioredis.Redis] = None

def get_redis() -> aioredis.Redis:
    """
    Retorna cliente Redis assíncrono singleton.
    -----------------
    decode_responses=True para retornar strings/float legíveis.
    """
    global _redis_client
    if _redis_client is None:
        _redis_client = aioredis.from_url(REDIS_URL, decode_responses=True)
    return _redis_client

# -----------------
# Leitura de saldo
# -----------------
async def get_saldo(motorista: str) -> float:
    """
    Retorna o saldo atual do motorista (float).
    Se não existir, retorna 0.0
    """
    r = get_redis()
    val = await r.get(f"saldo:{motorista}")
    return float(val) if val is not None else 0.0

# -----------------
# Incremento (atomic)
# -----------------
async def incrementar_saldo(motorista: str, valor: float) -> float:
    """
    Incrementa o saldo do motorista de forma atômica usando INCRBYFLOAT.
    Retorna o novo saldo (float).
    """
    r = get_redis()
    return await r.incrbyfloat(f"saldo:{motorista}", valor)
# ...existing code...
