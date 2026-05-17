from django.db import models


class DbUser(models.Model):
    username = models.CharField(max_length=64, unique=True)
    password = models.CharField(max_length=32)  # MD5
    real_name = models.CharField(max_length=64, blank=True, null=True)
    major = models.CharField(max_length=128, blank=True, null=True)
    avatar = models.CharField(max_length=256, blank=True, null=True)
    email = models.CharField(max_length=128, blank=True, null=True)
    phone = models.CharField(max_length=32, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_user"

    def __str__(self):
        return self.username
