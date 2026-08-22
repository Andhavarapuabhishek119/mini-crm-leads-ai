from django.contrib.auth import authenticate
from rest_framework import status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Lead
from .serializers import LeadSerializer
from .services.ai_service import AIServiceError, LeadAIService

@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    username, password = request.data.get("username"), request.data.get("password")
    if not username or not password: return Response({"detail": "Username and password are required."}, status=400)
    user = authenticate(username=username, password=password)
    if not user: return Response({"detail": "Invalid credentials."}, status=401)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key, "username": user.username})

@api_view(["GET"])
@permission_classes([AllowAny])
def health(request):
    return Response({"status": "ok"})

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all()
    serializer_class = LeadSerializer
    search_fields = ["name", "company", "email", "phone", "notes"]
    ordering_fields = ["created_at"]
    def get_queryset(self):
        qs = super().get_queryset()
        for field in ("status", "source"):
            value = self.request.query_params.get(field)
            if value: qs = qs.filter(**{field: value})
        return qs
    @action(detail=True, methods=["post"], url_path="ai-summary")
    def ai_summary(self, request, pk=None):
        lead = self.get_object()
        if not lead.notes.strip(): return Response({"error": "Please add lead notes before generating an AI summary."}, status=400)
        try:
            insight = LeadAIService().generate(lead)
            return Response({"summary": insight.summary, "next_action": insight.next_action})
        except AIServiceError as exc: return Response({"error": str(exc)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
