{{ config(materialized='table') }}
-- Organisaatio silvertaulu
select 
    organization_id,
    CASE WHEN organization_id = '1' THEN 'Prisma'
         WHEN organization_id = '2' THEN 'Alepa'
         WHEN organization_id = '3' THEN 'S-Market'
         WHEN organization_id = '4' THEN 'ABC'
         WHEN organization_id = '5' THEN 'Sale'
         ELSE 'Other' END AS org_name,
       
from {{ source("bronze", "source_organization") }}

