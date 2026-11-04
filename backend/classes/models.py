from django.db import models

class model_class(models.Model):
    name = models.CharField(max_length=20)
    class_code = models.CharField(max_length=8)
    teacher = models.ManyToOneRel(related_name='classes_owned')
    assignments = models.ManyToOneRel(related_name='class_assigned')