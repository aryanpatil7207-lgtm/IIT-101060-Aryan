
import pandas as pd
from pandasql import sqldf

df = pd.read_csv(r"/Users/aryan/Downloads/emp_hdr.csv")

pysqldf = lambda q: sqldf(q, globals())

q1 = """
SELECT *
FROM df
WHERE sal BETWEEN 1500 AND 2000
ORDER BY sal DESC;
"""

print("\nA. Employees with salary between 1500 and 2000:")
print(pysqldf(q1))


q2 = """
SELECT *
FROM df
ORDER BY deptno ASC, job ASC, sal DESC;
"""

print("\nB. Employees in sorted order:")
print(pysqldf(q2))


q3 = """
SELECT job,
       COUNT(*) AS total_employees,
       SUM(sal) AS total_salary,
       AVG(sal) AS average_salary,
       MAX(sal) AS maximum_salary,
       MIN(sal) AS minimum_salary
FROM df
GROUP BY job;
"""

print("\nC. Jobwise employee statistics:")
print(pysqldf(q3))
