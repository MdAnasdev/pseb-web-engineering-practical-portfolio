from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Department, Employee


def dashboard(request):
    context = {
        "total_departments": Department.objects.count(),
        "total_employees": Employee.objects.count(),
        "recent_employees": Employee.objects.order_by("-id")[:5],
    }
    return render(request, "employees/dashboard.html", context)


def department_list(request):
    departments = Department.objects.all()
    return render(request, "employees/department_list.html", {
        "departments": departments
    })


def department_add(request):
    if request.method == "POST":
        Department.objects.create(
            name=request.POST.get("name"),
            description=request.POST.get("description")
        )
        messages.success(request, "Department added successfully.")
        return redirect("department_list")

    return render(request, "employees/department_form.html")


def department_edit(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        department.name = request.POST.get("name")
        department.description = request.POST.get("description")
        department.save()
        messages.success(request, "Department updated successfully.")
        return redirect("department_list")

    return render(request, "employees/department_form.html", {
        "department": department
    })


def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    assigned_employees = department.employees.all()
    employee_count = assigned_employees.count()

    context = {
        "record_type": "Department",
        "record_name": department.name,
        "record_details": [
            ("Description", department.description or "No description"),
            ("Assigned Employees", employee_count),
        ],
        "cancel_url": "department_list",
        "can_delete": employee_count == 0,
        "warning": (
            f"This department has {employee_count} assigned employee(s). "
            "Reassign or remove those employees before deleting this department."
            if employee_count else ""
        ),
    }

    if request.method == "POST":
        # Recheck the relationship at deletion time.
        if department.employees.exists():
            context["can_delete"] = False
            context["warning"] = (
                "Deletion blocked: this department has assigned employees. "
                "Reassign or remove them first."
            )
            context["error"] = context["warning"]
            return render(request, "employees/delete_confirm.html", context)

        confirmed = request.POST.get("confirm_delete") == "yes"
        typed_name = request.POST.get("confirmation_text", "").strip()

        if not confirmed:
            context["error"] = "Please tick the confirmation checkbox."
        elif typed_name.casefold() != department.name.casefold():
            context["error"] = "The department name does not match. Please try again."
        else:
            department.delete()
            messages.success(request, "Department deleted successfully.")
            return redirect("department_list")

    return render(request, "employees/delete_confirm.html", context)


def employee_list(request):
    employees = Employee.objects.select_related("department").all()
    return render(request, "employees/employee_list.html", {
        "employees": employees
    })


def employee_add(request):
    if request.method == "POST":
        Employee.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            designation=request.POST.get("designation"),
            salary=request.POST.get("salary"),
            department_id=request.POST.get("department")
        )
        messages.success(request, "Employee added successfully.")
        return redirect("employee_list")

    return render(request, "employees/employee_form.html", {
        "departments": Department.objects.all()
    })


def employee_edit(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == "POST":
        employee.name = request.POST.get("name")
        employee.email = request.POST.get("email")
        employee.designation = request.POST.get("designation")
        employee.salary = request.POST.get("salary")
        employee.department_id = request.POST.get("department")
        employee.save()
        messages.success(request, "Employee updated successfully.")
        return redirect("employee_list")

    return render(request, "employees/employee_form.html", {
        "employee": employee,
        "departments": Department.objects.all()
    })


def employee_delete(request, pk):
    employee = get_object_or_404(
        Employee.objects.select_related("department"), pk=pk
    )

    context = {
        "record_type": "Employee",
        "record_name": employee.name,
        "record_details": [
            ("Email", employee.email),
            ("Designation", employee.designation),
            ("Department", employee.department.name),
            ("Salary", employee.salary),
        ],
        "cancel_url": "employee_list",
        "can_delete": True,
    }

    if request.method == "POST":
        confirmed = request.POST.get("confirm_delete") == "yes"
        typed_name = request.POST.get("confirmation_text", "").strip()

        if not confirmed:
            context["error"] = "Please tick the confirmation checkbox."
        elif typed_name.casefold() != employee.name.casefold():
            context["error"] = "The employee name does not match. Please try again."
        else:
            employee.delete()
            messages.success(request, "Employee deleted successfully.")
            return redirect("employee_list")

    return render(request, "employees/delete_confirm.html", context)
