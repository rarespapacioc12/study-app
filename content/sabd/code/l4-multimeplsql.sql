-- #region solutie
DECLARE
  v_a numtab_pnu := numtab_pnu(1, 2, 2, 3, 4);
  v_b numtab_pnu := numtab_pnu(3, 4, 5);
  v_c numtab_pnu;
  PROCEDURE p_afiseaza(p_text VARCHAR2, p_valoare BOOLEAN) IS   -- PUT_LINE nu acceptă BOOLEAN
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_text || CASE WHEN p_valoare THEN 'TRUE' WHEN NOT p_valoare THEN 'FALSE' ELSE 'NULL' END);
  END;
BEGIN
  v_c := v_a MULTISET UNION v_b;
  DBMS_OUTPUT.PUT_LINE('UNION: ' || CARDINALITY(v_c));
  v_c := v_a MULTISET UNION DISTINCT v_b;
  DBMS_OUTPUT.PUT_LINE('UNION DISTINCT: ' || CARDINALITY(v_c));
  v_c := v_a MULTISET INTERSECT v_b;
  DBMS_OUTPUT.PUT_LINE('INTERSECT: ' || CARDINALITY(v_c));
  v_c := v_a MULTISET EXCEPT v_b;
  DBMS_OUTPUT.PUT_LINE('EXCEPT: ' || CARDINALITY(v_c));
  v_c := SET(v_a);
  DBMS_OUTPUT.PUT_LINE('SET(a): ' || CARDINALITY(v_c));
  p_afiseaza('a IS A SET: ', v_a IS A SET);
  p_afiseaza('SET(a) IS A SET: ', SET(v_a) IS A SET);
  p_afiseaza('b SUBMULTISET OF a: ', v_b SUBMULTISET OF v_a);
END;
/
-- #endregion
