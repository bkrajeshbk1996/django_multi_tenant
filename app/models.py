from django.db import models

class MultiTenantBaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        
class Tenant(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=255, blank=False, null=False)

class Demand(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    title = models.CharField(max_length=255, blank=False, null=False)
    description = models.CharField(max_length=500, blank=False, null=False)
    project_id = models.ForeignKey('Project', on_delete= models.CASCADE)

class Grade(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=255, blank=False, null=False)

class Role(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=255, blank=False, null=False)

class Location(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=255, blank=False, null=False)

class Supply(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=255, blank=False, null=False)

class Project(MultiTenantBaseModel):
    id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=255, blank=False, null=False)
