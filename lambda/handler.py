import json


def handler(event, context):
    """
    AWS Lambda entry point — called by API Gateway.
    event["pathParameters"]["cliente_id"] contains the client ID.
    """
    cliente_id = (event.get("pathParameters") or {}).get("cliente_id")
    if not cliente_id:
        return _response(400, {"error": "cliente_id is required"})

    # TODO: import and call the recommendation pipeline
    # from app.pipeline import run
    # result = run(cliente_id)

    return _response(200, {"cliente_id": cliente_id, "recomendaciones": []})


def _response(status_code: int, body: dict) -> dict:
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body, ensure_ascii=False),
    }
