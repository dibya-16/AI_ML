USE dummydb;
SELECT * from employees;
select * from departments;

-- using without join

select employees.first_name, departments.department_name
from employees, departments
where employees.department_id=departments.department_id;

-- using join (best)

select employees.first_name, departments.department_name -- best
from employees JOIN departments ON employees.department_id=departments.department_id;

select employees.first_name, departments.department_name
from employees JOIN departments using(department_id); # good. but column name has to be same

-- self join
select * from employees;
-- kon employee'r jonno kon manager ache eta print korbo
select m.first_name as ManagerName,e.first_name as 'EmployeeName Under Manager'
from employees as e
join employees as m
on e.employee_id=m.manager_id;

-- left join 
-- emn dept name show,jader dept ah kono employee nei
SELECT departments.department_name
from departments LEFT JOIN employees
on departments.department_id= employees.department_id
WHERE employees.department_id IS NULL; -- department ache but employee nai.jegula null. oigula print hobe.

-- inner join/ join
-- employee'r first name,salary and dept er average salary theke koto kom paay sheta dekhabo
-- department_id → Inner query-এর employees table-এর column।
-- employees.department_id → Outer query-এর current employee-এর department_id।
select employees.first_name,employees.salary,
(select AVG(salary) from employees where department_id=employees.department_id)-employees.salary AS '(AVG Dept Salary-Employee Salary)'
from employees JOIN departments
ON employees.department_id=departments.department_id;

-- oi dept name show, jader minimum salary 5000 er beshi
select department_name
from employees JOIN departments
on employees.department_id= departments.department_id
GROUP BY department_name
HAVING MIN(salary)>5000;

-- oi dept name,min salary, avg salary show, jader minimum salary 5000 er beshi
select department_name, MIN(salary), AVG(salary)
from employees JOIN departments
on employees.department_id= departments.department_id
GROUP BY department_name
HAVING MIN(salary)>5000;





