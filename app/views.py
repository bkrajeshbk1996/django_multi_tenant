import json

from django.http import JsonResponse
from .models import Project

def project_list(request):
    print("request.tenant_id:", request.tenant_id)
    if request.method == "GET":
        projects = Project.objects.filter(tenant_id=request.tenant_id)
        data = [{"name": p.name} for p in projects]
        return JsonResponse(data, safe=False)
    elif request.method == "POST":
        try:
            body = json.loads(request.body)
            project = Project.objects.create(
                id=body["id"],
                name=body["name"]
            )
            return JsonResponse({"message": "Project created", "id": project.id})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    else:
        return JsonResponse({"error": "Method not allowed"}, status=405)
