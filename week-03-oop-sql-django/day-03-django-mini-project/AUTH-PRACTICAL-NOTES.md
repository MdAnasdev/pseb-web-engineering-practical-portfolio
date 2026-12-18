# Django Auth Practical — Notes & Review Answers

Project: CampusFlow (employees app). PDF wala structure `tbc/cms/hr` tha,
hamara project `config/employees` hai, is liye app label `hr` ki jagah
`employees` use hua (masalan `employees.view_department`). Access policy
bilkul PDF wali hai: Manager = sirf Department CRUD, Operator = sirf
Employee CRUD, dono login/logout/home.

## Kya implement hua

- `config/settings.py`: `LOGIN_URL='login'`, `LOGIN_REDIRECT_URL='dashboard'`,
  `LOGOUT_REDIRECT_URL='login'`
- `employees/urls.py`: built-in `LoginView` (`registration/login.html`) aur
  `LogoutView` routes
- `templates/registration/login.html`: existing base template ke saath login page
- `employees/views.py`: har CRUD view par `@login_required` +
  `@permission_required(..., raise_exception=True)` sahi permission ke saath;
  dashboard par sirf permitted counts
- `employees/models.py`: `Employee.department` par `on_delete=models.PROTECT`
  + migration `0002_alter_employee_department`; department delete par
  `ProtectedError` handle karke "Move employees before deleting this
  department." error
- Navigation (`base.html`): sirf permitted links, username, POST logout form
- `employees/forms.py`: `DepartmentForm` / `EmployeeForm` (ModelForm);
  invalid employee form errors ke saath wapas aata hai, redirect nahi hota
- `employees/management/commands/setup_auth_roles.py`: Manager/Operator
  groups + `manager1`/`operator1` users; password environment variable
  (`MANAGER_PASSWORD` / `OPERATOR_PASSWORD`) ya command argument se,
  hardcode nahi

## Test results

`python manage.py test` — **14 tests, sab pass** (Django 5.2.20):

- Anonymous user dashboard/departments/employees se login par redirect
- Login page load, login ke baad dashboard
- Manager: departments 200, employees 403 (list/add/edit)
- Operator: employees 200, departments 403 (list/add/edit)
- Dashboard counts: manager ko sirf departments, operator ko sirf employees
- Protected deletion: employee attached department delete nahi hota,
  error message aata hai, employee bacha rehta hai; empty department
  manager delete kar sakta hai
- Invalid employee form errors ke saath wapas, record nahi banta
- Logout (POST) ke baad login par redirect, protected page phir login mangta hai

Setup command bhi local test DB par do dafa chala kar verify kiya:
manager1 ko sirf 4 department permissions, operator1 ko sirf 4 employee
permissions, dono staff/superuser nahi. Test passwords kahin save/commit nahi hue.

## Chalane ke steps (apne laptop par)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
$env:MANAGER_PASSWORD="apna-strong-password"
$env:OPERATOR_PASSWORD="apna-strong-password"
python manage.py setup_auth_roles
python manage.py runserver
```

Phir http://127.0.0.1:8000/login/ par manager1 / operator1 se login karke
PDF section 10/11 wala workflow test karein: manager department banaye,
operator employee add kare, direct URL par 403 dekhe, attached department
delete karne par protected message dekhe.

## Review questions (PDF section 11) — jawab

**1. What is the purpose of a decorator in Python?**
Decorator ek function ko wrap karta hai taake asal function ko dobara likhe
baghair us se pehle ya baad mein extra behavior chal sakay, masalan logging
ya login check. `@log_call` likhna `greet = log_call(greet)` ke barabar hai;
wrapper asal arguments leta hai, extra kaam karta hai, phir asal function ka
result wapas kar deta hai. Django isi tareeqay se views ki hifazat karta hai.

**2. How does authentication differ from authorization?**
Authentication poochhta hai "tum kon ho?" — username/password se pehchan.
Authorization poochhta hai "tum kya kar sakte ho?" — permissions se ijazat.
Login hona kaafi nahi; manager1 login hai lekin employee page ki permission
nahi, is liye 403 milta hai.

**3. What is the difference between login_required and permission_required?**
`login_required` sirf check karta hai ke user signed in hai ya nahi; anonymous
ko login page par bhej deta hai. `permission_required` us se aage ja kar
specific permission check karta hai (masalan `employees.delete_department`);
`raise_exception=True` ke saath permission na ho to HTTP 403 Forbidden milta hai.

**4. Why use group permissions rather than checking usernames?**
Group ek role hai: permissions ek jagah define hoti hain aur jitne users ko
chaaho assign kar do. Username check karne se har naya user code change
mangta hai, ghalti ka chance barhta hai, aur role badalna mushkil ho jata hai.
Group se manager/operator ki policy saaf, repeatable aur admin se manageable hai.

**5. Why is hiding navigation links insufficient?**
Link chhupana sirf usability hai, security nahi. User URL seedha type karke
page khol sakta hai, masalan operator `/departments/add/` likh de. Asal
hifazat view par `permission_required` decorator deta hai, jo direct URL par
bhi 403 deta hai. Dono saath honay chahiyein: menu saaf, view mehfooz.

**6. What problem does models.PROTECT solve in this project?**
Pehle `Employee.department` par CASCADE tha: manager department delete karta
to us ke employees bhi khud delete ho jate, halanke manager ko employee
delete ki permission hi nahi — ye indirect deletion tha. PROTECT isay rokta
hai: jab tak employees attached hain, department delete nahi hoga aur
`ProtectedError` aayega; pehle operator employees move/remove kare, phir
manager khaali department delete kar sakta hai.
