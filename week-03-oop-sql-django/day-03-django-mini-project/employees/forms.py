from django import forms

from .models import Department, Employee


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter department name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Enter description"}),
        }


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["name", "email", "designation", "salary", "department"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter employee name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "example@email.com"}),
            "designation": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. Software Engineer"}),
            "salary": forms.NumberInput(attrs={"class": "form-control", "min": "0", "step": "0.01", "placeholder": "Enter salary"}),
            "department": forms.Select(attrs={"class": "form-select"}),
        }
