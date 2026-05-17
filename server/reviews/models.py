from django.db import models


class DbCourseReview(models.Model):
    user = models.ForeignKey("users.DbUser", on_delete=models.CASCADE, db_column="user_id")
    course = models.ForeignKey("courses.DbCourse", on_delete=models.CASCADE, db_column="course_id")
    rating = models.SmallIntegerField()  # 1-5
    content = models.TextField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = "db_course_review"

    def __str__(self):
        return f"Review {self.id}"
