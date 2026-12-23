from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    student_class = models.CharField(max_length=50)

    def __str__(self):
        return self.user.first_name
    
class SubjectProgress(models.Model):
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='subject_progress'
    )
    subject = models.CharField(max_length=100)
    percentage = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('student', 'subject')

    def __str__(self):
        return f"{self.student.username} - {self.subject}"
