-- #region solutie
-- a) cel puțin aceleași: nu există proiect al lui 200 la care e să nu fi lucrat
SELECT e.employee_id, e.last_name
FROM   employees e
WHERE  e.employee_id <> 200
AND    NOT EXISTS (SELECT 1 FROM works_on w200
                   WHERE  w200.employee_id = 200
                   AND    NOT EXISTS (SELECT 1 FROM works_on w
                                      WHERE  w.employee_id = e.employee_id
                                      AND    w.project_id  = w200.project_id))
ORDER  BY e.employee_id;

-- b) cel mult aceleași: nu există proiect al lui e la care 200 să nu fi lucrat
SELECT e.employee_id, e.last_name
FROM   employees e
WHERE  e.employee_id <> 200
AND    EXISTS (SELECT 1 FROM works_on w WHERE w.employee_id = e.employee_id)
AND    NOT EXISTS (SELECT 1 FROM works_on w
                   WHERE  w.employee_id = e.employee_id
                   AND    w.project_id NOT IN (SELECT project_id FROM works_on WHERE employee_id = 200))
ORDER  BY e.employee_id;

-- c) exact aceleași: ambele incluziuni
SELECT e.employee_id, e.last_name
FROM   employees e
WHERE  e.employee_id <> 200
AND    NOT EXISTS (SELECT 1 FROM works_on w200
                   WHERE  w200.employee_id = 200
                   AND    NOT EXISTS (SELECT 1 FROM works_on w
                                      WHERE  w.employee_id = e.employee_id
                                      AND    w.project_id  = w200.project_id))
AND    NOT EXISTS (SELECT 1 FROM works_on w
                   WHERE  w.employee_id = e.employee_id
                   AND    w.project_id NOT IN (SELECT project_id FROM works_on WHERE employee_id = 200))
ORDER  BY e.employee_id;
-- #endregion
