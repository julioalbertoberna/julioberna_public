delete from INTEGRATION where day = 'YYYY-MM-DD'

insert into INTEGRATION 
select distinct
'YYYY-MM-DD' as day,
*  --seleccionar campos y poner mas transformaciones
from SANDBOX;

