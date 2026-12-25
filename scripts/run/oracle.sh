#!/bin/bash
# Rulează scripturi SQL*Plus în containerul study-oracle, fiecare într-o schemă proprie readusă la starea inițială.
#   oracle.sh <folder cu lucrări> [nr. lucrători]   – fiecare lucrare NUME are NUME.sql; NUME.dirty = modifică schema
# Scrie rezultatele în /tmp/iesiri/<lot>/NUME.out
IN=$1; N=${2:-4}; LOT=$(basename "$IN"); OUT=/tmp/iesiri/$LOT; rm -rf "$OUT"; mkdir -p "$OUT/luat"
export NLS_LANG=AMERICAN_AMERICA.AL32UTF8 TZ=UTC
DB=//localhost:1521/FREEPDB1
reset() {
  sqlplus -s -L "/ as sysdba" >"$OUT/reset_$1.log" 2>&1 <<S
WHENEVER SQLERROR EXIT 1
ALTER SESSION SET CONTAINER = FREEPDB1;
BEGIN FOR s IN (SELECT sid, serial# n FROM v\$session WHERE username = '$1') LOOP EXECUTE IMMEDIATE 'ALTER SYSTEM KILL SESSION ''' || s.sid || ',' || s.n || ''' IMMEDIATE'; END LOOP; END;
/
DROP USER IF EXISTS $1 CASCADE;
CREATE USER $1 IDENTIFIED BY studiu DEFAULT TABLESPACE users QUOTA UNLIMITED ON users;
GRANT CREATE SESSION, ALTER SESSION, CREATE TABLE, CREATE VIEW, CREATE SEQUENCE, CREATE PROCEDURE, CREATE TRIGGER, CREATE TYPE, CREATE SYNONYM, CREATE JOB, SELECT_CATALOG_ROLE TO $1;
CONNECT $1/studiu@$DB
SET DEFINE ON
@/w/db/hr.sql
@/w/db/pregatire.sql
S
  if grep -qE "ORA-|SP2-|Warning" "$OUT/reset_$1.log"; then echo "RESET EȘUAT"; cat "$OUT/reset_$1.log" | tail -20; exit 1; fi
}
# Cel mult 5 lucrări odată în tot containerul, oricâte rulări ar fi pornite în paralel.
loc() { while :; do for s in 1 2 3 4 5; do exec 9>/tmp/loc$s; flock -n 9 && return; done; sleep 0.2; done; }
worker() {
  local U=$(echo "s_${LOT//[^a-z0-9]/}_$1" | tr a-z A-Z) murdar=1 f n
  for f in "$IN"/*.sql; do
    n=$(basename "$f" .sql); mkdir "$OUT/luat/$n" 2>/dev/null || continue
    loc
    [ $murdar = 1 ] && { reset $U || return; murdar=0; }
    ( cd "$IN"; SQLPATH=/w/code timeout 90 sqlplus -s -L $U/studiu@$DB @/run1/antet.sql "$f" ) >"$OUT/$n.out" 2>&1 </dev/null || echo "error cod $?" >>"$OUT/$n.out"
    [ -e "$IN/$n.dirty" ] && murdar=1
    exec 9>&-
  done
  sqlplus -s "/ as sysdba" >/dev/null 2>&1 <<S
ALTER SESSION SET CONTAINER = FREEPDB1;
DROP USER IF EXISTS $U CASCADE;
S
}
for i in $(seq $N); do worker $i & done; wait
