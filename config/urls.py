from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This says: Any web address that starts with "api/", send it over to api/urls.py to figure out.
    path('api/', include('api.urls')), 
]