{{ config(materialized='table') }}
-- Kauppojen silvertaulu, tässä tapauksessa vain läpijuoksutus ilman businesslogiikkaa
select *
from {{ source("bronze", "source_stores") }}

