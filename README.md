# ...existing code...
# TransFlow - protótipo

Instalação local (venv):
1. python -m venv .venv
2. .venv\Scripts\activate
3. pip install -r requirements.txt
4. export vars (ou use .env):
   - MONGO_URI (padrão: mongodb://mongo:27017)
   - REDIS_URL (padrão: redis://redis:6379/0)
   - RABBIT_URL (padrão: amqp://guest:guest@rabbitmq/)
5. Rodar consumer em background (opcional):
   python -m src.consumer
6. Rodar app:
   uvicorn src.main:app --host 0.0.0.0 --port 8000

Ou com Docker Compose:
  docker-compose up --build

Endpoints:
- POST /corridas  (body = Corrida)
- GET /corridas
- GET /corridas/{forma_pagamento}
- GET /saldo/{motorista}

# ...existing code...