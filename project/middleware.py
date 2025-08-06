from threading import local

from django.http import JsonResponse

from app.models import Tenant

_request_store = local()

def get_current_tenant():
    return getattr(_request_store, 'tenant_id', None)

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        tenant_id = request.headers.get("TENANT-ID")

        if not tenant_id:
            print("⚠️ Missing TENANT-ID header.")
            return JsonResponse({"error": "Missing tenant"}, status=400)

        try:
            tenant = Tenant.objects.get(id=tenant_id)
        except Tenant.DoesNotExist:
            print(f"⚠️ Invalid tenant ID: {tenant_id}")
            return JsonResponse({"error": "Invalid tenant"}, status=400)

        request.tenant = tenant
        return self.get_response(request)