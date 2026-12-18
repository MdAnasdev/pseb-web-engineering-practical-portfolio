from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DepartmentForm, EmployeeForm
from .models import Department, Employee


@login_required
def dashboard(request):
    """Home page: dono roles aa sakte hain, lekin counts sirf permitted."""
    context = {}
    if request.user.has_perm("employees.view_department"):
        context["total_departments"] = Department.objects.count()
    if request.user.has_perm("employees.view_employee"):
        context["total_employees"] = Employee.objects.count()
        context["recent_employees"] = Employee.objects.select_related("department").order_by("-id")[:5]
    return render(request, "employees/dashboard.html", context)


# ---------------- Department CRUD (sirf Manager) ----------------

@login_required
@permission_required("employees.view_department", raise_exception=True)
def department_list(request):
    departments = Department.objects.all()
    return render(request, "employees/department_list.html", {"departments": departments})


@login_required
@permission_required("employees.add_department", raise_exception=True)
def department_add(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department added successfully.")
            return redirect("department_list")
    else:
        form = DepartmentForm()
    return render(request, "employees/department_form.html", {"form": form})


@login_required
@permission_required("employees.change_department", raise_exception=True)
def department_edit(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("department_list")
    else:
        form = DepartmentForm(instance=department)
    return render(request, "employees/department_form.html", {"form": form, "department": department})


@login_required
@permission_required("employees.delete_department", raise_exception=True)
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    employee_count = department.employees.count()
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
            "Move employees before deleting this department."
            if employee_count else ""
        ),
    }
    if request.method == "POST":
        confirmed = request.POST.get("confirm_delete") == "yes"
        typed_name = request.POST.get("confirmation_text", "").strip()
        if employee_count:
            context["error"] = "Move employees before deleting this department."
        elif not confirmed:
            context["error"] = "Please tick the confirmation checkbox."
        elif typed_name.casefold() != department.name.casefold():
            context["error"] = "The department name does not match. Please try again."
        else:
            try:
                department.delete()
            except ProtectedError:
                context["can_delete"] = False
                context["error"] = "Move employees before deleting this department."
                return render(request, "employees/delete_confirm.html", context)
            messages.success(request, "Department deleted successfully.")
            return redirect("department_list")
    return render(request, "employees/delete_confirm.html", context)


# ---------------- Employee CRUD (sirf Operator) ----------------

@login_required
@permission_required("employees.view_employee", raise_exception=True)
def employee_list(request):
    employees = Employee.objects.select_related("department").all()
    return render(request, "employees/employee_list.html", {"employees": employees})


@login_required
@permission_required("employees.add_employee", raise_exception=True)
def employee_add(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee added successfully.")
            return redirect("employee_list")
    else:
        form = EmployeeForm()
    return render(request, "employees/employee_form.html", {"form": form})


@login_required
@permission_required("employees.change_employee", raise_exception=True)
def employee_edit(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee updated successfully.")
            return redirect("employee_list")
    else:
        form = EmployeeForm(instance=employee)
    return render(request, "employees/employee_form.html", {"form": form, "employee": employee})


@login_required
@permission_required("employees.delete_employee", raise_exception=True)
def employee_delete(request, pk):
    employee = get_object_or_404(Employee.objects.select_related("department"), pk=pk)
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
