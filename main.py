"""Local development server only. Cloud deployment uses lambda/handler.py."""
import importlib

from fastapi import FastAPI

# 'lambda' is a Python reserved word, so we load the module dynamically
_lambda_mod = importlib.import_module("lambda.handler")
lambda_handler = _lambda_mod.handler

app = FastAPI(
    title="AGA Recommendations API",
    version="1.0.0",
    description="Local dev wrapper — mimics API Gateway calling the Lambda handler.",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/v1/recommendations/{cliente_id}")
def get_recommendations(cliente_id: str):
    event = {"pathParameters": {"cliente_id": cliente_id}}
    result = lambda_handler(event, {})
    return result

