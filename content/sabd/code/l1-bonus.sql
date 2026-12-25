-- #region solutie
CREATE TABLE bonus_pnu (
  id_bonus NUMBER GENERATED ALWAYS AS IDENTITY CONSTRAINT pk_bonus_pnu PRIMARY KEY,
  cod_ang  NUMBER(6) CONSTRAINT fk_bonus_emp_pnu REFERENCES emp_pnu(employee_id),
  valoare  NUMBER(8,2)
);

INSERT INTO bonus_pnu (cod_ang, valoare)
SELECT employee_id,
       CASE WHEN salary < 3000 THEN salary * 0.20
            WHEN salary < 7000 THEN salary * 0.10
            ELSE salary * 0.05
       END
FROM   emp_pnu
WHERE  department_id = 50;
-- #endregion
