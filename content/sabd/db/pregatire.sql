-- Copiile de lucru cu sufixul pnu și obiectele ajutătoare ale laboratoarelor 1-10, reconstituite:
-- scripturile 01_init_tabele.sql și 01_pregatire.sql lipsesc din materiale. Numele care apar în laboratoare sunt
-- păstrate (emp_pnu, dep_pnu, fk_emp_dep_pnu, erori_pnu ...); restul sunt alese aici.
-- Se rulează după hr.sql. Idempotent: șterge și recreează tot, deci este și scriptul de resetare.
SET VERIFY OFF
DEFINE sufix = pnu
BEGIN
  FOR o IN (SELECT object_name, object_type FROM user_objects
            WHERE object_name IN (SELECT UPPER(COLUMN_VALUE || '_&sufix') FROM TABLE(sys.odcivarchar2list(
              'emp','dep','jobs','loc','reg','tari','istoric','job_grades','proiecte','lucreaza','bonus','org_tab','mesaje','retired_emps','erori',
              'jurnal_erori','program','audit_sal','ordine','numtab','emp_seq','dep_seq','verifica_program')))
              AND object_type IN ('TABLE','SEQUENCE','TYPE','PROCEDURE')) LOOP
    EXECUTE IMMEDIATE 'DROP ' || o.object_type || ' ' || o.object_name ||
      CASE o.object_type WHEN 'TABLE' THEN ' CASCADE CONSTRAINTS PURGE' WHEN 'TYPE' THEN ' FORCE' END;
  END LOOP;
END;
/
-- Laborator 1: copiile. CREATE TABLE ... AS SELECT nu copiază cheile și constrângerile CHECK, deci le adăugăm.
CREATE TABLE reg_&sufix AS SELECT * FROM regions;
CREATE TABLE tari_&sufix AS SELECT * FROM countries;
CREATE TABLE loc_&sufix AS SELECT * FROM locations;
CREATE TABLE dep_&sufix AS SELECT * FROM departments;
CREATE TABLE jobs_&sufix AS SELECT * FROM jobs;
CREATE TABLE emp_&sufix AS SELECT * FROM employees;
CREATE TABLE istoric_&sufix AS SELECT * FROM job_history;
CREATE TABLE job_grades_&sufix AS SELECT * FROM job_grades;
CREATE TABLE proiecte_&sufix AS SELECT * FROM projects;
CREATE TABLE lucreaza_&sufix AS SELECT * FROM works_on;
ALTER TABLE reg_&sufix ADD CONSTRAINT pk_reg_&sufix PRIMARY KEY (region_id);
ALTER TABLE tari_&sufix ADD CONSTRAINT pk_tari_&sufix PRIMARY KEY (country_id);
ALTER TABLE tari_&sufix ADD CONSTRAINT fk_tari_reg_&sufix FOREIGN KEY (region_id) REFERENCES reg_&sufix;
ALTER TABLE loc_&sufix ADD CONSTRAINT pk_loc_&sufix PRIMARY KEY (location_id);
ALTER TABLE loc_&sufix ADD CONSTRAINT fk_loc_tari_&sufix FOREIGN KEY (country_id) REFERENCES tari_&sufix;
ALTER TABLE dep_&sufix ADD CONSTRAINT pk_dep_&sufix PRIMARY KEY (department_id);
ALTER TABLE dep_&sufix ADD CONSTRAINT fk_dep_loc_&sufix FOREIGN KEY (location_id) REFERENCES loc_&sufix;
ALTER TABLE jobs_&sufix ADD CONSTRAINT pk_jobs_&sufix PRIMARY KEY (job_id);
ALTER TABLE emp_&sufix ADD CONSTRAINT pk_emp_&sufix PRIMARY KEY (employee_id);
ALTER TABLE emp_&sufix ADD CONSTRAINT uk_emp_email_&sufix UNIQUE (email);
ALTER TABLE emp_&sufix ADD CONSTRAINT ck_emp_sal_&sufix CHECK (salary > 0);
ALTER TABLE emp_&sufix ADD CONSTRAINT fk_emp_dep_&sufix FOREIGN KEY (department_id) REFERENCES dep_&sufix(department_id);
ALTER TABLE emp_&sufix ADD CONSTRAINT fk_emp_job_&sufix FOREIGN KEY (job_id) REFERENCES jobs_&sufix;
ALTER TABLE emp_&sufix ADD CONSTRAINT fk_emp_mgr_&sufix FOREIGN KEY (manager_id) REFERENCES emp_&sufix;
ALTER TABLE dep_&sufix ADD CONSTRAINT fk_dep_mgr_&sufix FOREIGN KEY (manager_id) REFERENCES emp_&sufix;
ALTER TABLE istoric_&sufix ADD CONSTRAINT pk_istoric_&sufix PRIMARY KEY (employee_id, start_date);
ALTER TABLE istoric_&sufix ADD CONSTRAINT fk_istoric_emp_&sufix FOREIGN KEY (employee_id) REFERENCES emp_&sufix;
ALTER TABLE proiecte_&sufix ADD CONSTRAINT pk_proiecte_&sufix PRIMARY KEY (project_id);
ALTER TABLE proiecte_&sufix ADD CONSTRAINT fk_proiecte_mgr_&sufix FOREIGN KEY (project_manager) REFERENCES emp_&sufix;
ALTER TABLE lucreaza_&sufix ADD CONSTRAINT pk_lucreaza_&sufix PRIMARY KEY (project_id, employee_id);
ALTER TABLE lucreaza_&sufix ADD CONSTRAINT fk_lucreaza_proiect_&sufix FOREIGN KEY (project_id) REFERENCES proiecte_&sufix;
ALTER TABLE lucreaza_&sufix ADD CONSTRAINT fk_lucreaza_emp_&sufix FOREIGN KEY (employee_id) REFERENCES emp_&sufix;
-- Laborator 2
ALTER TABLE emp_&sufix ADD (vechime VARCHAR2(200));
CREATE TABLE org_tab_&sufix (cod_tab NUMBER(4) PRIMARY KEY, text_tab VARCHAR2(100));
CREATE TABLE mesaje_&sufix (rezultate VARCHAR2(500));
CREATE TABLE bonus_&sufix (id_bonus NUMBER GENERATED ALWAYS AS IDENTITY,
  cod_ang NUMBER(6) CONSTRAINT fk_bonus_emp_&sufix REFERENCES emp_&sufix, valoare NUMBER(8,2));
-- Laborator 3
CREATE TABLE retired_emps_&sufix (employee_id NUMBER(6), last_name VARCHAR2(25), job_id VARCHAR2(10), manager_id NUMBER(6),
  hire_date DATE, leavedate DATE, salary NUMBER(8,2), commission_pct NUMBER(2,2), department_id NUMBER(4));
-- Laborator 4
CREATE OR REPLACE TYPE numtab_&sufix AS TABLE OF NUMBER;
/
-- Laboratoarele 7 și 10
CREATE SEQUENCE emp_seq_&sufix START WITH 1000 INCREMENT BY 1 NOCACHE;
CREATE SEQUENCE dep_seq_&sufix START WITH 400 INCREMENT BY 10 NOCACHE;
-- Laborator 8
CREATE TABLE erori_&sufix (cod NUMBER, mesaj VARCHAR2(200));
CREATE TABLE jurnal_erori_&sufix (id NUMBER GENERATED ALWAYS AS IDENTITY, data_ora TIMESTAMP DEFAULT SYSTIMESTAMP,
  utilizator VARCHAR2(128) DEFAULT USER, unitate VARCHAR2(100), cod NUMBER, mesaj VARCHAR2(512), backtrace VARCHAR2(4000));
-- Laborator 9
CREATE TABLE program_&sufix (zile_permise VARCHAR2(40), ora_start NUMBER(2), ora_stop NUMBER(2));
INSERT INTO program_&sufix VALUES ('MON,TUE,WED,THU,FRI', 8, 18);
CREATE TABLE audit_sal_&sufix (utilizator VARCHAR2(128), data_ora DATE, cod_ang NUMBER(6), sal_vechi NUMBER(8,2), sal_nou NUMBER(8,2));
CREATE TABLE ordine_&sufix (nr NUMBER GENERATED ALWAYS AS IDENTITY, mesaj VARCHAR2(100));
CREATE OR REPLACE PROCEDURE verifica_program_&sufix IS
  v_p program_&sufix%ROWTYPE;
BEGIN
  SELECT * INTO v_p FROM program_&sufix;
  IF INSTR(v_p.zile_permise, TO_CHAR(SYSDATE, 'DY', 'NLS_DATE_LANGUAGE=ENGLISH')) = 0
     OR TO_NUMBER(TO_CHAR(SYSDATE, 'HH24')) NOT BETWEEN v_p.ora_start AND v_p.ora_stop - 1 THEN
    RAISE_APPLICATION_ERROR(-20810, 'operatie permisa doar in timpul programului');
  END IF;
END;
/
COMMIT;
