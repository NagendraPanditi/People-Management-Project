CREATE DATABASE People_management_db;

USE People_management_db;
SELECT * FROM people_data;
SELECT Department, COUNT(*) as Total_Employee FROM people_data GROUP BY Department;
SELECT Gender, COUNT(*) as Total_Peoples FROM people_data GROUP BY Gender; 
SELECT Department, ROUND(AVG(Salary),2) as Avg_salary FROM people_data GROUP BY Department;
SELECT Department, sum(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*) as Attrition_Percentage FROM people_data GROUP BY Department;
SELECT ExperienceYears, ROUND(AVG(ManagerRating),2) as Avg_Performance FROM People_data GROUP BY ExperienceYears ORDER BY ExperienceYears;

SHOW TABLES; 
DESCRIBE TABLE People_data; 
DROP DATABASE People_management_db;
