from django.db import models


class DbCourseType(models.Model):
    name = models.CharField(max_length=64)
    sort_order = models.IntegerField(default=0)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_course_type"

    def __str__(self):
        return self.name


class DbCourse(models.Model):
    type = models.ForeignKey("DbCourseType", on_delete=models.RESTRICT, db_column="type_id")
    name = models.CharField(max_length=128)
    cover = models.CharField(max_length=256, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    teacher = models.CharField(max_length=64, blank=True, null=True)
    credit = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    duration_hours = models.IntegerField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_course"

    def __str__(self):
        return self.name
