with source as (
    select * from {{ source('ecom_raw', 'raw_users') }}
)
select
    user_id::varchar as user_id,
    name::varchar as user_name,
    email::varchar as email,
    signup_date::date as signup_date,
    city::varchar as city
from source