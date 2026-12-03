from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import TuModelo
from .serializers import TipoSerializer

class TipoViewSet(viewsets.ModelViewSet):
    queryset = TuModelo.objects.all()
    serializer_class = TipoSerializer
    permission_classes = [AllowAny]