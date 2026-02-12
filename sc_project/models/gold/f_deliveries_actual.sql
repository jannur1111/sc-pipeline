{{ config(materialized='table') }}
-- Goldtason toimitusfaktataulu, joka yhdistää toimitukset, myymälät, organisaatiot ja kaluston raporttia varten
-- Toimitusten ydinfakta silver tasolta
with deliveries as (
    select
        delivery_id,
        store_id,
        equipment_id,
        planned_datetime,
        actual_delivery_time,
        delivery_success,
        delay_minutes,
        delay_reason
    from {{ ref('silver_deliveries_actual') }}
),
-- Myymälöiden ja organisaatioiden välinen joinaus
stores as (
    select
        store_id,
        organization_id
    from {{ ref('silver_stores') }}
),
-- Organisaatiodimensio
organizations as (
    select
        organization_id,
        org_name
    from {{ ref('silver_organization') }}
),
-- Kalustodimensio
equipment as (
    select
        equipment_id,
        equipment_type
    from {{ ref('silver_equipment') }}
),
-- Joinataan faktat & dimensiot
joined as (
    select
        d.delivery_id,
        d.store_id,
        s.organization_id,
        o.org_name,
        d.equipment_id,
        e.equipment_type,
        date(d.actual_delivery_time) as date_id,
        d.planned_datetime,
        d.actual_delivery_time,
        d.delivery_success,
        d.delay_minutes,
        d.delay_reason
    from deliveries d
    left join stores s
        on d.store_id = s.store_id
    left join organizations o
        on s.organization_id = o.organization_id
    left join equipment e
        on d.equipment_id = e.equipment_id
)

select
    delivery_id,
    store_id,
    organization_id,
    org_name,
    equipment_id,
    equipment_type,
    date_id,
    planned_datetime,
    actual_delivery_time,
    delay_minutes,
    delivery_success,
    delay_reason,
    -- Lasketaan myöhästymisen taso
    case 
        when delay_minutes <= 5 then 'Ajallaan'
        when delay_minutes <= 15 then 'Hieman myöhässä'
        else 'Pahasti myöhässä'
    end as delay_level,
    -- SLA laskenta, jos myöhässä 15min tai alle = ok, jos yli 15min = not ok
    case 
        when delay_minutes <= 15 then 'SLA ok'
        else 'SLA ei ok'
    end as sla_met
from joined
