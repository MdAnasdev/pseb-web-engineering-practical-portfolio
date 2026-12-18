# CampusFlow — Department & Employee Management (Django)

Django mini project with authentication & authorization (auth practical).

## Access policy

| Resource | Manager | Operator |
|---|---|---|
| Department CRUD | Allowed | Denied (403) |
| Employee CRUD | Denied (403) | Allowed |
| Login / logout / home | Allowed | Allowed |

Operators still see department names in the employee form dropdown.
Deleting a department that still has employees is blocked
(`on_delete=models.PROTECT`).

## Run it (apne laptop par)

```bash
python -m venv venv
venv\Scripts\activate        # Windows; macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # admin ke liye (groups check karne ko)
```

## Manager / Operator users banana

Password khud set karna hai, code mein koi password nahi hai.
Environment variables se dein:

```bash
# Windows PowerShell
$env:MANAGER_PASSWORD="apna-strong-password"
$env:OPERATOR_PASSWORD="apna-strong-password"
python manage.py setup_auth_roles
```

```bash
# macOS / Linux
MANAGER_PASSWORD='apna-strong-password' OPERATOR_PASSWORD='apna-strong-password' python manage.py setup_auth_roles
```

Ye command `Manager` / `Operator` groups (sahi permissions ke saath) aur
`manager1` / `operator1` ordinary users (staff/superuser nahi) bana deti hai.
Dobara chalana safe hai.

Phir:

```bash
python manage.py runserver
```

- Login: http://127.0.0.1:8000/login/
- Home/dashboard: http://127.0.0.1:8000/
- Departments: http://127.0.0.1:8000/departments/ (sirf manager1)
- Employees: http://127.0.0.1:8000/employees/ (sirf operator1)

## Tests

```bash
python manage.py test
```

14 tests: anonymous redirect, manager/operator allowed + 403,
dashboard counts sirf permitted, protected department deletion,
invalid employee form errors, login/logout.
