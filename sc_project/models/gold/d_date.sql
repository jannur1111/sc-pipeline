{{ config(materialized='table') }}
-- Simppeli calendar dimensio, oikeessa elämässä erilainen
select distinct
    date(actual_delivery_time) as date_id,
    year(actual_delivery_time) as year,
    month(actual_delivery_time) as month,
    day(actual_delivery_time) as day,
    dayofweek(actual_delivery_time) as weekday,
    extract('YEAROFWEEK', date_id)::VARCHAR(4) || '' || extract('week', date_id)::VARCHAR(2) as year_week
from {{ ref('silver_deliveries_actual') }}