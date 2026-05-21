import uuid
from fastapi import FastAPI
from datetime import datetime, timezone
# const nomedavariavel = valor

app = FastAPI(
  title="DevBlog API",
  version="1.0.0",
)

# tipo de Requisição
# C -> CREATE : POST
# R -> READ : GET
# U -> UPDATE: PUT , PATCH
# D -> DELETE: DELETE

posts = [
    {
        "id": str(uuid.uuid4()),
        "title": "O que é React?",
        "content": "React é uma biblioteca JavaScript criada pelo Facebook para construir interfaces de usuário. Ela é baseada em componentes reutilizáveis e utiliza um DOM virtual para otimizar a renderização.",
        "flag": ["react", "frontend"],
        "created_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "id": str(uuid.uuid4()),
        "title": "TypeScript vale a pena?",
        "content": "Sim. TypeScript adiciona tipagem estática ao JavaScript, permitindo detectar erros antes mesmo de rodar o código. Em projetos reais, isso reduz bugs, melhora a produtividade do time e torna o código mais seguro.",
        "flag": ["typescript", "frontend", "dev"],
        "created_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Git Flow no mercado real",
        "content": "No mercado, seu commit é sua assinatura. Um commit bem escrito mostra profissionalismo. Times usam branches, pull requests, code review e commits semânticos (feat:, fix:, refactor:) diariamente.",
        "flag": ["git", "dev"],
        "created_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "id": str(uuid.uuid4()),
        "title": "Por que FastAPI?",
        "content": "FastAPI é um framework Python moderno, rápido e com suporte nativo a tipagem. Ele gera documentação Swagger automaticamente, tem validação de dados integrada e performance comparável a Node.js e Go.",
        "flag": ["python", "backend"],
        "created_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "id": str(uuid.uuid4()),
        "title": "CSS moderno com Tailwind",
        "content": "TailwindCSS é um framework CSS utility-first. Em vez de escrever CSS customizado, você aplica classes utilitárias diretamente no HTML. A versão 4 funciona como plugin do Vite e não precisa de arquivo de configuração.",
        "flag": ["frontend", "css"],
        "created_at": datetime.now(timezone.utc).isoformat(),
    },
]


@app.get('/')
def hello():
  return {"message" : "Hello world!"}

@app.get("/posts")
def listar_posts():
    return posts

