import os

class SimpleCorsMiddleware:
    def __init__(self, get_response): self.get_response = get_response
    def __call__(self, request):
        origin = request.headers.get("Origin")
        allowed = os.getenv(
            "ALLOWED_ORIGINS",
            "http://localhost:5173,http://localhost:5174,http://127.0.0.1:5173,http://127.0.0.1:5174",
        ).split(",")
        if request.method == "OPTIONS":
            response = __import__("django.http", fromlist=["HttpResponse"]).HttpResponse(status=204)
        else: response = self.get_response(request)
        if origin in allowed:
            response["Access-Control-Allow-Origin"] = origin
            response["Access-Control-Allow-Headers"] = "Authorization, Content-Type"
            response["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
        return response
