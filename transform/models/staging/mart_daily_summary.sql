with base as (
    select * from {{ ref('stg_sessions') }}
),

summary as (
    select
        session_date,
        app,
        count(*) as total_sessions,
        round(sum(duration_minutes), 2) as total_minutes,
        round(avg(duration_minutes), 2) as avg_session_minutes,
        max(duration_minutes) as longest_session_minutes
    from base
    group by session_date, app
    order by session_date desc, total_minutes desc
)

select * from summary

