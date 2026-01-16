from pathlib import Path
from django.conf import settings
from django.http import FileResponse, Http404

def spa(request):
    index_path = Path(settings.BASE_DIR) / "frontend" / "dist" / "index.html"
    if not index_path.exists():
        raise Http404("Frontend build not found. Run: cd frontend && npm run build")
    return FileResponse(open(index_path, "rb"), content_type="text/html")
