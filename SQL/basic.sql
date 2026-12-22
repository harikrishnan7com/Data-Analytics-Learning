insert into employees 
values(2,"Maja",25000.00,"2021-02-03","2343423232","dfg@gamil.com"),
	   (3,"raja",34000.00,"2021-03-31","2343423421","jeo@gmail.com"),
       (4,"King",34300.33,"2022-04-22","2345890212","efg@gmail.com");

select * from employees;

select emp_name, salary from employees;

select emp_name as name, salary as coolie from employees;

select * from employees where emp_id = 2;

select * from employees where emp_id !=2;

select * from employees where emp_name="Jack";

select * from employees where salary >= 30000;

select * from employees where salary < 25000;

