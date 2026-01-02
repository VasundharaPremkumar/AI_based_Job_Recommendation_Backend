create database job_db;
use job_db;

CREATE TABLE jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    skills VARCHAR(200),
    experience INT,
    location VARCHAR(50),
    salary INT
);

INSERT INTO jobs (title, skills, experience, location, salary) VALUES
('Python Developer', 'python,flask,django', 2, 'Bangalore', 600000),

('Machine Learning Engineer', 'python,ml,deep learning', 3, 'Hyderabad', 900000),

('Backend Developer', 'python,flask,mysql', 1, 'Bangalore', 500000),

('Data Analyst', 'python,sql,excel', 0, 'Chennai', 400000),

('Full Stack Developer', 'python,flask,react', 2, 'Bangalore', 700000),

('AI Engineer', 'python,ml,ai', 4, 'Pune', 1200000),

('Software Engineer', 'java,python,oops', 1, 'Bangalore', 550000),

('Web Developer', 'html,css,flask', 0, 'Mysore', 350000);

select * from jobs;
