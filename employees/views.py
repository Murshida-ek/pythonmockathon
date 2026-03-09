

# Create your views here.
from django.shortcuts import render,redirect,get_object_or_404
from .models import Employees
from .forms import EmployeesForm,RegisterForm
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required


def register(request):
    form = RegisterForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request,user)
        return redirect('employee_list')

    return render(request,'register.html',{'form':form})


@login_required
def employee_list(request):
    employees = Employees.objects.all()
    return render(request,'employee_list.html',{'employees':employees})


@login_required
def add_employee(request):
    form = EmployeesForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('employee_list')

    return render(request,'add_employee.html',{'form':form})


@login_required
def edit_employee(request,id):
    employee = get_object_or_404(Employees,id=id)
    form = EmployeesForm(request.POST or None,instance=employee)

    if form.is_valid():
        form.save()
        return redirect('employee_list')

    return render(request,'edit_employee.html',{'form':form})


@login_required
def delete_employee(request,id):
    employee = get_object_or_404(Employees,id=id)
    employee.delete()
    return redirect('employee_list')