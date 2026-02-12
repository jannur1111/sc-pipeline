{{ config(materialized='table') }}
-- Silvertaulu toimituksille
select 
    delivery_id,
    store_id,
    equipment_id,
    planned_datetime,
    actual_delivery_time,
    status,
    CASE 
        WHEN status = '1' THEN 'Late'
        WHEN status = '2' THEN 'On Time'
            ELSE 'Unknown' 
        END AS delivery_success,
    CASE
        WHEN delay_reason = '01' THEN 'Asiakas ei paikalla'
        WHEN delay_reason = '02' THEN 'Kuljettaja myöhässä'
        WHEN delay_reason = '03' THEN 'Este purkaessa'
        WHEN delay_reason = '04' THEN 'Muu syy'
            ELSE 'null'
    END AS delay_reason,
    datediff('minute', planned_datetime, actual_delivery_time) AS delay_minutes
from {{ source("bronze", "source_deliveries_actual") }}
