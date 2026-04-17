{% snapshot dim_products_snapshot %}

{{
    config(
      target_database='ecom_db',
      target_schema='dev_marts',
      unique_key='product_id',
      strategy='check',
      check_cols=['price', 'category'],
      invalidate_hard_deletes=True
    )
}}

select * from {{ ref('stg_products') }}

{% endsnapshot %}