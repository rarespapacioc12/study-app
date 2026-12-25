-- #region solutie
-- liniile greșite, cu numele proiectului și al angajatului
SELECT w.project_id, p.project_name, w.employee_id, e.last_name, w.start_date, w.end_date
FROM   works_on w
       JOIN projects  p ON p.project_id  = w.project_id
       JOIN employees e ON e.employee_id = w.employee_id
WHERE  w.end_date < w.start_date;

-- pe copie: ștergem data greșită (cea corectă trebuie aflată), apoi interzicem asemenea date
UPDATE lucreaza_pnu
SET    end_date = NULL
WHERE  end_date < start_date;

ALTER TABLE lucreaza_pnu ADD CONSTRAINT ck_lucreaza_date_pnu CHECK (end_date >= start_date);
-- #endregion
