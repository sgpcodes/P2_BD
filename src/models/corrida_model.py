
"""
Modelos Pydantic para as corridas.
Cada classe representa a estrutura esperada nos documentos do MongoDB
e nas cargas de evento que trafegam pelo broker.
-----------------
Classes:
- Passageiro: dados do passageiro
- Motorista: dados do motorista
- Corrida: documento principal da corrida
-----------------
Validações e helpers:
- validator em valor_corrida para garantir não negativo
- to_mongo para serializar para MongoDB
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, Any

# -----------------
# Passageiro
# -----------------
class Passageiro(BaseModel):
    nome: str = Field(..., example="João")
    telefone: str = Field(..., example="99999-1111")

# -----------------
# Motorista
# -----------------
class Motorista(BaseModel):
    nome: str = Field(..., example="Carla")
    nota: Optional[float] = Field(None, example=4.8)

# -----------------
# Corrida (documento principal)
# -----------------
class Corrida(BaseModel):
    id_corrida: str = Field(..., example="abc123")
    passageiro: Passageiro
    motorista: Motorista
    origem: str = Field(..., example="Centro")
    destino: str = Field(..., example="Inoã")
    valor_corrida: float = Field(..., example=35.5)
    forma_pagamento: str = Field(..., example="DigitalCoin")

    @validator("valor_corrida")
    def valor_must_be_positive(cls, v: float) -> float:
        """
        Valida que o valor da corrida não seja negativo.
        -----------------
        Levanta ValueError se v < 0
        """
        if v < 0:
            raise ValueError("valor_corrida deve ser não negativo")
        return v

    def to_mongo(self) -> Dict[str, Any]:
        """
        Retorna dict pronto para inserir/atualizar no MongoDB.
        -----------------
        Use este método sempre que for persistir o modelo.
        """
        return self.dict()
