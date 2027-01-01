-- 1.
-- Primary Key: A Primary Key is a column that uniquely identifies each row in a table. It cannot have duplicate or NULL values.

-- Foreign Key: A Foreign Key is a column that connects two tables. It refers to the Primary Key of another table. It can have duplicate values.

-- Main Difference: Primary Key identifies a record, while Foreign Key creates a relationship between two tables.

-- 2.
-- Self Join: A Self Join is a type of SQL join where a table is joined with itself. It is used to compare rows within the same table.
-- Example:
USE dummydb;
SELECT * FROM employees;
SELECT 
    e1.first_name,
    e1.manager_id
FROM employees e1
JOIN employees e2
ON e1.manager_id = e2.manager_id
AND e1.employee_id < e2.employee_id;

-- 3.

CREATE DATABASE Company;
USE Company;
CREATE TABLE Employees (
    Employee_Id INT PRIMARY KEY,
    First_Name VARCHAR(50),
    Last_Name VARCHAR(50),
    Date_of_Birth DATE,
    Department_Id INT,
    Salary DECIMAL(10,2)
);
CREATE TABLE Projects (
    Project_Id INT PRIMARY KEY,
    Project_Name VARCHAR(100),
    Start_Date DATE,
    End_Date DATE,
    Budget DECIMAL(12,2)
);
CREATE TABLE Employee_Projects (
    Employee_Id INT,
    Project_Id INT,

    PRIMARY KEY (Employee_Id, Project_Id),

    FOREIGN KEY (Employee_Id)
    REFERENCES Employees(Employee_Id),

    FOREIGN KEY (Project_Id)
    REFERENCES Projects(Project_Id)
);


-- 4.
USE dummydb;

SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 2;

-- 5.
SELECT 
    d.department_name,
    COUNT(e.employee_id) AS total_employees
FROM departments d
JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name;

-- 6.
-- INNER JOIN: Returns only the records that have matching values in both tables.
-- Example:
SELECT e.first_name, d.department_name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id;

-- LEFT JOIN: Returns all records from the left table (employees) and matching records from the right table (departments). If there is no match, it returns NULL.
-- Example:
SELECT e.first_name, d.department_name
FROM employees e
LEFT JOIN departments d
ON e.department_id = d.department_id;

-- RIGHT JOIN: Returns all records from the right table (departments) and matching records from the left table (employees). If there is no match, it returns NULL.
-- Example:

SELECT e.first_name, d.department_name
FROM employees e
RIGHT JOIN departments d
ON e.department_id = d.department_id;

-- CROSS JOIN: Returns all possible combinations of rows from both tables (Cartesian Product).
-- Example: 
SELECT e.first_name, d.department_name
FROM employees e
CROSS JOIN departments d;
-- 7.
-- Common Table Expression (CTE): A Common Table Expression (CTE) is a temporary result set in SQL that makes complex queries easier to read and understand. It is created using the WITH keyword and can be used within a single SQL query.
WITH AvgSalary AS (
    SELECT AVG(salary) AS average_salary
    FROM employees
)
SELECT first_name, salary
FROM employees
WHERE salary > (SELECT average_salary FROM AvgSalary);
-- 8.
SELECT first_name, last_name
FROM employees
WHERE salary < (
    SELECT salary
    FROM employees
    WHERE first_name = 'Steven'
    AND last_name = 'King'
);
-- 9.
SELECT 
    d.department_name,
    e.first_name,
    e.last_name
FROM departments d
JOIN employees e
ON d.manager_id = e.employee_id;

-- 10.
SELECT DISTINCT city
FROM locations l
JOIN departments d
ON l.location_id = d.location_id;