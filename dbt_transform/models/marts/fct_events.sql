{{ config(materialized='incremental', unique_key='event_id') }}

with events as (
    select * from {{ ref('stg_events') }}
    {% if is_incremental() %}
    -- This makes the pipeline efficient by only processing new events
    where ingested_at > (select max(ingested_at) from {{ this }})
    {% endif %}
),

products as (
    select * from {{ ref('dim_products_snapshot') }}
)

select
    e.event_id,
    e.user_id,
    e.product_id,
    p.dbt_scd_id as product_sk, -- The surrogate key from our snapshot
    e.event_type,
    e.event_timestamp,
    e.platform,
    p.price as product_price_at_time_of_event, -- Captures the exact price at the moment of the event
    e.ingested_at
from events e
left join products p
    on e.product_id = p.product_id
    -- The Point-in-Time Join logic:
    and e.event_timestamp >= p.dbt_valid_from
    and coalesce(e.event_timestamp < p.dbt_valid_to, true)