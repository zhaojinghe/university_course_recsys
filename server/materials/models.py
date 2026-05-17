from django.db import models


class DbMaterial(models.Model):
    course = models.ForeignKey("courses.DbCourse", on_delete=models.CASCADE, db_column="course_id")
    title = models.CharField(max_length=128)
    file_path = models.CharField(max_length=256)
    file_type = models.CharField(max_length=32, blank=True, null=True)
    size_kb = models.IntegerField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = "db_material"

    def __str__(self):
        return self.title
