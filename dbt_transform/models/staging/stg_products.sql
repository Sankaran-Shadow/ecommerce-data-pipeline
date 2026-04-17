with source as (
    select * from {{ source('ecom_raw', 'raw_products') }}
)
select
    product_id::varchar as product_id,
    product_name::varchar as product_name,
    category::varchar as category,
    price::float as price
from source