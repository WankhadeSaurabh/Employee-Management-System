from django.shortcuts import render
from .models import EmpModel

# Create your views here.

def  index(request):
    return render(request,"index.html",context={})

def addemp(request):
    return render(request,"addemp.html",context={})

def updateemp(request):
    return render(request,"updateemp.html",context={})

def deleteemp(request):
    return render(request,"deleteemp.html",context={})

def listemp(request):
    return render(request,"listemp.html",context={})

def insertemp(request):
    empno = request.GET.get("empno")
    empname = request.GET.get('empname')
    emplastname = request.GET.get('emplastname')
    empjob = request.GET.get('empjob')
    empsalary = request.GET.get('empsalary')
    EmpModel.objects.create(empno=empno , empname =empname ,emplastname =emplastname, empjob = empjob , empsalary = empsalary) # empno is filed name and  empno is varible name 
    res= render(request, 'addemp.html', context={})
    return res

def modifyemp(request):
    empno = request.GET.get('empno')
    empsalary = request.GET.get('empsalary')
    emp = EmpModel.objects.get(empno = empno)
    emp.empsalary = empsalary
    emp.save()
    return render(request, "updateemp.html", context={})

def removeemp(request):
    empno= request.GET.get('empno')
    emp = EmpModel.objects.get(empno=empno)
    emp.delete()
    return render(request,'deleteemp.html',context={})

def displayviewemp(request):
    qs = EmpModel.objects.all()
    return render(request,'listemp.html', context={'emp':qs})