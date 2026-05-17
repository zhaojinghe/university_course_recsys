from django.db import models


class DbPost(models.Model):
    user = models.ForeignKey("users.DbUser", on_delete=models.CASCADE, db_column="user_id")
    title = models.CharField(max_length=128)
    content = models.TextField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_post"

    def __str__(self):
        return self.title


class DbReply(models.Model):
    post = models.ForeignKey("DbPost", on_delete=models.CASCADE, db_column="post_id")
    user = models.ForeignKey("users.DbUser", on_delete=models.CASCADE, db_column="user_id")
    content = models.TextField()
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = "db_reply"

    def __str__(self):
        return f"Reply {self.id}"
