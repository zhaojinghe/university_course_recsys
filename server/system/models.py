from django.db import models


class DbSystemConfig(models.Model):
    config_key = models.CharField(max_length=64, unique=True)
    config_value = models.TextField(blank=True, null=True)
    remark = models.CharField(max_length=128, blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_system_config"

    def __str__(self):
        return self.config_key
