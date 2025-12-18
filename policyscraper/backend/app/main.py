from fastapi import FastAPI
from app.routes import bills


from dotenv import load_dotenv
load_dotenv()


app = FastAPI(
    title="PolicyPop API",
    description="Civic-tech API for Indian bills",
    version="0.1.0"
)

app.include_router(bills.router)


@app.get("/")
def root():
    return {"message": "PolicyPop API is running"}
