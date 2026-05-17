from django.db import models


class DbExam(models.Model):
    title = models.CharField(max_length=128)
    course = models.ForeignKey(
        "courses.DbCourse", on_delete=models.SET_NULL, null=True, db_column="course_id"
    )
    total_score = models.IntegerField(default=100)
    duration_minutes = models.IntegerField(default=60)
    start_time = models.DateTimeField(blank=True, null=True)
    end_time = models.DateTimeField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    class Meta:
        managed = False
        db_table = "db_exam"

    def __str__(self):
        return self.title


class DbExamQuestion(models.Model):
    exam = models.ForeignKey("DbExam", on_delete=models.CASCADE, db_column="exam_id")
    question_type = models.CharField(max_length=16)  # choice, judge
    content = models.TextField()
    options_json = models.TextField(blank=True, null=True)
    answer = models.CharField(max_length=512)
    score = models.IntegerField(default=10)
    sort_order = models.IntegerField(default=0)

    class Meta:
        managed = False
        db_table = "db_exam_question"

    def __str__(self):
        return self.content[:50]


class DbExamRecord(models.Model):
    exam = models.ForeignKey("DbExam", on_delete=models.CASCADE, db_column="exam_id")
    user = models.ForeignKey("users.DbUser", on_delete=models.CASCADE, db_column="user_id")
    score = models.IntegerField(blank=True, null=True)
    answers_json = models.TextField(blank=True, null=True)
    submit_time = models.DateTimeField(blank=True, null=True)
    create_time = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = "db_exam_record"

    def __str__(self):
        return f"Record {self.id}"
