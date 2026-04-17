with source as (
    select * from {{ source('ecom_raw', 'raw_events') }}
)
select
    raw_payload:event_id::varchar as event_id,
    raw_payload:user_id::varchar as user_id,
    raw_payload:product_id::varchar as product_id,
    raw_payload:event_type::varchar as event_type,
    raw_payload:event_timestamp::timestamp as event_timestamp,
    raw_payload:platform::varchar as platform,
    ingested_at
from source