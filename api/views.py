from rest_framework import viewsets, filters
from core.models import CaseFile
from .serializers import CaseFileListSerializer, CaseFileDetailSerializer


class CaseFileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CaseFile.objects.all().prefetch_related("tags")
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["code", "title", "summary", "location_main"]
    ordering_fields = ["occurred_at", "threat_level", "code"]
    ordering = ["-occurred_at"]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return CaseFileDetailSerializer
        return CaseFileListSerializer
