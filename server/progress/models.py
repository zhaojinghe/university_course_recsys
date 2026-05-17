from django.db import models


class DbLearningRecord(models.Model):
    user = models.ForeignKey("users.DbUser", on_delete=models.CASCADE, db_column="user_id")
    course = models.ForeignKey("courses.DbCourse", on_delete=models.CASCADE, db_column="course_id")
    progress_percent = models.IntegerField(default=0)
    study_minutes = models.IntegerField(default=0)
    last_study_time = models.DateTimeField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_learning_record"
        unique_together = (("user", "course"),)

    def __str__(self):
        return f"{self.user_id}-{self.course_id}"
