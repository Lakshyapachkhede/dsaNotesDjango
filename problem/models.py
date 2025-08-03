from django.db import models
import datetime

class Problem(models.Model):
    EASY = 'E'
    MEDIUM = 'M'
    HARD = 'H'

    DIFFICULTY_CHOICES = [
        (EASY, 'Easy'),
        (MEDIUM, 'Medium'),
        (HARD, 'Hard'),
    ]

    title = models.CharField(max_length=2000)
    code = models.TextField()
    notes = models.TextField(null=True, blank=True)
    gfgLink = models.CharField(max_length=1000,null=True, blank=True)
    leetCodeLink = models.CharField(max_length=1000,null=True, blank=True)
    otherLink = models.CharField(max_length=1000,null=True, blank=True)
    date = models.DateField(default=datetime.date.today)
    difficulty = models.CharField(
        max_length=1,
        choices=DIFFICULTY_CHOICES,
        default=EASY,
    )
    
    
    def __str__(self):
        return self.title
