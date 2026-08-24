from django.contrib import admin
from django.http import JsonResponse
from django.views.static import serve
from django.urls import include, path, re_path

from config.settings import FRONTEND_DIR

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', lambda request: JsonResponse({"status": "ok", "service": "isp-engineer-backend"})),
    path('api/auth/', include('accounts.urls')),
    path('api/courses/', include('courses.urls')),
    re_path(r'^(?P<path>style\.css|site-animations\.js|site-app\.js|auth\.js|landing-right-hero\.png)$', serve, {"document_root": str(FRONTEND_DIR)}),
    path('', include('webapp.urls')),
]
