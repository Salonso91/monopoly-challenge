import warnings
warnings.filterwarnings("ignore")

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Desafio do banco imobilário")
app.include_router(router)


if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", reload=True)
