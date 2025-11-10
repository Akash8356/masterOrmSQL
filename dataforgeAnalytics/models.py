from django.db import models
import uuid
from django.utils import timezone

# Create your models here.
class Organizations(models.Model):
    id  = models.UUIDField(default=uuid.uuid4,primary_key=True)
    organization = models.CharField(max_length=50)
    created_at =  models.DecimalField(default=timezone.now().timestamp(),max_digits=20,decimal_places=10)
    

    def __str__(self):
        return f"{self.organization}"
    class Meta:
        db_table = "organizations"

class Users(models.Model):
    user_id = models.UUIDField(default=uuid.uuid4,primary_key= True)
    user_name = models.CharField(max_length=30)
    email = models.EmailField(max_length=30,null=False)
    name = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DecimalField(max_digits=20,decimal_places=10,default=timezone.now().timestamp())
    organizations_fk = models.ForeignKey(Organizations,null=False,editable=False,on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.user_name}"
    class Meta:
        db_table = "users"
    
class Projects(models.Model):
    project_id = models.UUIDField(default=uuid.uuid4,primary_key=True)
    project_name = models.TextField()
    slug = models.TextField()
    metadata = models.JSONField(default={})
    created_at = models.DecimalField(max_digits=20,decimal_places=10,default=timezone.now().timestamp())

    def __str__(self):
        return f"{self.project_name}"

    class Meta:
        db_table = "projects"

class Events(models.Model):
    id = models.BigAutoField(primary_key=True)
    event_type = models.TextField()
    user_fk =  models.ForeignKey(Users,on_delete=models.CASCADE)
    project_fk = models.ForeignKey(Projects,on_delete=models.CASCADE)
    occurred_at = models.DecimalField(max_digits=20,decimal_places=10,default=timezone.now().timestamp())
    def __str__(self):
        return f"{self.event_type}"
    
    class Meta:
        db_table = "events"

class EventProperties(models.Model):
    id = models.BigAutoField(primary_key=True)
    event_fk = models.ForeignKey(Events,on_delete=models.CASCADE)
    key = models.TextField()
    value = models.TextField()
    def __str__(self):
        return f"{self.key}"
    class Meta:
        db_table = "event_properties"

class Role(models.Model):
    id = models.AutoField(primary_key=True)
    name =  models.TextField(unique=True)
    def __str__(self):
        return f"{self.name}"
    class Meta:
        db_table = "role"

class Permissions(models.Model):
    id = models.AutoField(primary_key=True)
    codename = models.TextField(unique = True)
    desc = models.TextField()
    def __str__(self):
        return f"{self.codename}"
    class Meta:
        db_table = "permissions"
class RolePermission(models.Model):
    role = models.ForeignKey(Role,on_delete=models.CASCADE)
    permission = models.ForeignKey(Permissions,on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.role}-{self.permission}"
    class Meta:
        # unique_key = (('role','permission'))
        db_table = "role_permissions"

class UserRole(models.Model):
    user_id = models.ForeignKey(Users,on_delete=models.CASCADE)
    role_id = models.ForeignKey(Role,on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.user_id}-{self.role_id}"
    class Meta:
        # unique_key = (('user_id','role_id'))
        db_table = "user_role"
    
class FeatureFlag(models.Model):
    id = models.UUIDField(default=uuid.uuid4,primary_key=True)
    project_fk = models.ForeignKey(Projects,on_delete = models.CASCADE)
    key = models.TextField()
    enabled =  models.BooleanField(default=True)
    conditions = models.JSONField(default={})
    created_at = models.DecimalField(max_digits=20,decimal_places=10,default=timezone.now().timestamp())
    def __str__(self):
        return f"{self.key}"
    class Meta :
        db_table = "FetureFlag"
    
class FlageEvalution(models.Model):
    id = models.AutoField(primary_key=True)
    feature_flag_id = models.ForeignKey(FeatureFlag,on_delete=models.CASCADE)
    user_id = models.UUIDField()
    evaluated_at =  models.DecimalField(max_digits=20,decimal_places=10,default=timezone.now().timestamp())
    result = models.BooleanField(default=False)
    reason = models. TextField(blank=True,null=True)
    class Meta:
        db_table =  "flag_evalution"

