from fastapi import FastAPI

app = FastAPI(
    title="My First FastAPI",
    description="My API documentation using Swagger UI",
    version="1.0.0"
)

@app.get("/", tags=["Hello World"], summary="Welcome API")
def hello_world():
    return {"message": "Hello World"}
