from django.db import models

# Create your models here.
class EmpModel(models.Model):
    empno = models.IntegerField(primary_key=True)
    empname= models.CharField(max_length=20)
    emplastname= models.CharField(max_length=20)
    empjob = models.CharField(max_length=20)
    empsalary = models.FloatField()
    class Meta:
        db_table ='Emp'

