from django.urls import path
from app.views import project_list

urlpatterns = [
    path("", project_list),
    path("projects/", project_list),
]
# Placeholder for Django URLs
