<div align="center">

#  WEB ENGINEERING
### Practical Learning Portfolio

**From fundamentals to functional web applications.**

A hands-on portfolio documenting my journey through the  
PSEB Web Engineering Track — with practical exercises, assignments,  
programming concepts, database development, and Django projects.

<br>

![Track](https://img.shields.io/badge/Track-Web%20Engineering-7664e8?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In%20Progress-f0a34a?style=for-the-badge)
![Python](https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Framework-Django-092E20?style=for-the-badge&logo=django&logoColor=white)

<br>

[ Explore the Portfolio ](#-learning-roadmap) ·
[ Technologies ](#-technology-stack) ·
[ Featured Project ](#-featured-project)

</div>

---

## ✦ About This Repository

This repository is my practical documentation of the **PSEB Web Engineering Track**.

Instead of keeping exercises and assignments scattered, this portfolio organizes the work into structured weekly modules.

Each module focuses on building a specific set of skills, combining theoretical understanding with hands-on implementation.

> **Learning by building. Understanding by implementing. Improving through practice.**

---

## ◈ Learning Roadmap

A visual overview of the journey so far.

```mermaid
flowchart TD
    A["01 · HTML & CSS<br/>Web Fundamentals"] --> B["02 · Python<br/>Programming & OOP"]
    B --> C["03 · SQL & Django<br/>Database & Web Development"]
    C --> D["Functional Web Applications"]

    style A fill:#eeeaff,stroke:#7664e8,color:#171b36
    style B fill:#eeeaff,stroke:#7664e8,color:#171b36
    style C fill:#eeeaff,stroke:#7664e8,color:#171b36
    style D fill:#171b36,stroke:#7664e8,color:#ffffff
```

## 📚 Weekly Modules

<details open>
<summary><strong>01 — HTML & CSS | Web Fundamentals</strong></summary>

<br>

**Focus:** Understanding how websites are structured and styled.

Topics include:

- HTML document structure and semantic elements
- Common HTML tags and attributes
- CSS selectors and styling
- Layout fundamentals
- Building structured web pages

**Folder:** `week-01-html-css/`

</details>

<details>
<summary><strong>02 — Python | Programming Fundamentals</strong></summary>

<br>

**Focus:** Developing programming logic and understanding object-oriented programming.

Topics include:

- Variables, data types and operators
- Conditional statements and loops
- Python collections
- Functions and constructors
- Object-oriented programming
- Encapsulation, inheritance, polymorphism and abstraction
- Practical programming assignments

**Featured assignment:** Service Order System

**Folder:** `week-02-python/`

</details>

<details>
<summary><strong>03 — OOP, SQL & Django | Web Application Development</strong></summary>

<br>

**Focus:** Connecting programming concepts with databases and backend web development.

Topics include:

- Object-oriented programming in practice
- Relational database fundamentals
- SQL and database operations
- Django project structure
- Models, views and URL routing
- Templates and static files
- CRUD operations
- Database integration

**Featured project:** CampusFlow — Department & Employee Management System

**Folder:** `week-03-oop-sql-django/`

</details>

---

## 🚀 Featured Project

<div align="center">

### CampusFlow
**Department & Employee Management System**

A Django-based web application for managing institutional departments and employee records.

</div>

### What it includes

| Feature | Description |
|:--|:--|
| Dashboard | Overview of departments and employees |
| Departments | Create, view, update and delete departments |
| Employees | Manage employee records and details |
| Database | Relational data management using Django ORM |
| Validation | Confirmation and safeguards for record deletion |
| Interface | Responsive Bootstrap-based interface |

### Application workflow

```mermaid
flowchart LR
    U["User"] --> UI["CampusFlow Interface"]
    UI --> V["Django Views"]
    V --> M["Django Models / ORM"]
    M --> DB[("SQLite Database")]
    DB --> M
    M --> V
    V --> UI

    style U fill:#eeeaff,stroke:#7664e8,color:#171b36
    style UI fill:#eeeaff,stroke:#7664e8,color:#171b36
    style V fill:#eeeaff,stroke:#7664e8,color:#171b36
    style M fill:#eeeaff,stroke:#7664e8,color:#171b36
    style DB fill:#171b36,stroke:#7664e8,color:#fff
```

**Project location:** `week-03-oop-sql-django/day-03-django-mini-project/`

---

## 🛠 Technology Stack

<div align="center">

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?style=flat-square&logo=bootstrap&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white)

</div>

---

## 📁 Repository Structure

```text
pseb-web-engineering-practical-portfolio/
│
├── week-01-html-css/
│   └── day-01-html-css/
│
├── week-02-python/
│   ├── day-01-python-basics/
│   ├── day-02-functions-control-flow/
│   ├── day-03-collections-loops/
│   └── README.md
│
├── week-03-oop-sql-django/
│   ├── day-01-object-oriented-programming/
│   ├── day-02-sql-practice/
│   └── day-03-django-mini-project/
│       ├── config/
│       ├── employees/
│       ├── templates/
│       ├── static/
│       └── manage.py
│
└── README.md
```

---

## 🎯 Learning Objectives

- [x] Explore HTML and CSS fundamentals.
- [x] Practice Python programming concepts.
- [x] Implement object-oriented programming.
- [x] Work with relational database concepts.
- [x] Build a Django-based management application.
- [ ] Continue improving application functionality.
- [ ] Expand practical exercises and documentation.

---

## 🌱 Development Philosophy

This repository is more than a collection of completed tasks.

It represents a practical progression:

**Learn → Practice → Build → Debug → Improve**

The goal is to develop a stronger understanding of web engineering through consistent implementation and progressively more complete projects.

---

<div align="center">

### ✦ Built with curiosity. Improved through practice.

**PSEB Web Engineering Practical Portfolio**

<sub>Learning in progress · Building one concept at a time.</sub>

</div>
---

<div align="center">

**Maintained by:** Muhammad Anas  
**Program:** PSEB Web Engineering Bootcamp  
**Track:** Web Engineering

</div>

---

## Learning Log

### 26 Dec 2026 — PSEB Week 5: Django Authentication

Today I continued with PSEB Week 5 and focused on Django authentication. I reviewed how Django handles users, login and logout, and protecting views so that only signed-in users can access them. Next, I will apply these concepts in a small practical exercise and test the full sign-in flow.

---

## Projects

- **Week 1 — HTML and CSS:** layout, styling and responsive page practice (`week-01-html-css/`).
- **Week 2 — Python:** core Python concepts and small practical exercises (`week-02-python/`).
- **Week 3 — OOP, SQL and Django:** object-oriented programming, relational database concepts and a Django management application (`week-03-oop-sql-django/`).
- **Python practice:** standalone function examples (`python-practice/`).
- **Study notes:** short notes on Django authentication and SQL basics (`notes/`).
