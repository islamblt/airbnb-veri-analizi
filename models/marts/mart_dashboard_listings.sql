
{{ config(materialized='table') }}

 /*
 Bu model Power BI dashboard ve makine öğrenmesi
 çalışmaları için hazırlanmıştır.
 Her Airbnb ilanını ayrı bir satırda tutar.
 */

select
    listing_id,
    listing_name,
    host_id,
    host_name,
    neighbourhood_group,
    neighbourhood,
    latitude,
    longitude,
    room_type,
    price,
    minimum_nights,
    number_of_reviews,
    last_review,
    reviews_per_month,
    calculated_host_listings_count,
    availability_365

from {{ ref('stg_airbnb_listings') }}

where price > 0
