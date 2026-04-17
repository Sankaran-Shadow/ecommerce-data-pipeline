{{ config(materialized='table') }}

select
    user_id,
    user_name,
    email,
    signup_date,
    city
from {{ ref('stg_users') }}