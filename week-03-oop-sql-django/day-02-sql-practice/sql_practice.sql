
-- Week 03: SQL Practice
-- Database and Table Operations

-- 1. Create Database
CREATE DATABASE education_management;

USE education_management;

-- 2. Create Department Table
CREATE TABLE departments (
    department_id INT PRIMARY KEY AUTO_INCREMENT,
    department_name VARCHAR(100) NOT NULL,
    location VARCHAR(100)
);

-- 3. Create Employee Table
CREATE TABLE employees (
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    salary DECIMAL(10, 2),
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

-- 4. Insert Department Records
INSERT INTO departments (department_name, location)
VALUES
('Artificial Intelligence', 'Islamabad'),
('Computer Science', 'Lahore'),
('Software Engineering', 'Karachi');

-- 5. Insert Employee Records
INSERT INTO employees (employee_name, email, salary, department_id)
VALUES
('Ayesha Khan', 'ayesha@example.com', 75000, 1),
('Sara Ahmed', 'sara@example.com', 85000, 2),
('Ali Raza', 'ali@example.com', 65000, 1),
('Usman Malik', 'usman@example.com', 90000, 3);

-- 6. Retrieve All Records
SELECT * FROM departments;
SELECT * FROM employees;

-- 7. Filtering Records
SELECT * FROM employees
WHERE salary > 70000;

-- 8. Sorting Records
SELECT * FROM employees
ORDER BY salary DESC;

-- 9. Update a Record
UPDATE employees
SET salary = 80000
WHERE employee_id = 1;

-- 10. Delete a Record
DELETE FROM employees
WHERE employee_id = 4;

-- 11. JOIN: Employees with Department Names
SELECT
    employees.employee_name,
    employees.salary,
    departments.department_name
FROM employees
INNER JOIN departments
ON employees.department_id = departments.department_id;

-- 12. Aggregate Functions
SELECT COUNT(*) AS total_employees
FROM employees;

SELECT AVG(salary) AS average_salary
FROM employees;

SELECT MAX(salary) AS highest_salary
FROM employees;

-- 13. GROUP BY
SELECT
    department_id,
    COUNT(*) AS employee_count,
    AVG(salary) AS average_salary
FROM employees
GROUP BY department_id;
