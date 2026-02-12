{{ config(materialized='table') }}
-- Silvertaulu kuljetuskalustolle
select 
    equipment_id,
    equipment_type,
    CASE WHEN equipment_type = 'Truck' THEN 'DB_Schenker'
         WHEN equipment_type = 'Van' THEN 'Inex'
         ELSE 'Other' END AS Carrier,
       
from {{ source("bronze", "source_equipment") }}

