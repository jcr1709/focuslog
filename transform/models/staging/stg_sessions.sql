with source as (
    select * from raw_sessions
),

cleaned as (
    select
        event_id,
        app,
        session_start::timestamp as session_start,
        duration_seconds,
        round(duration_seconds / 60.0, 2) as duration_minutes,
        device,
        ingested_at::timestamp as ingested_at,
        date_trunc('hour', session_start::timestamp) as session_hour,
        cast(session_start as date) as session_date
    from source
    where event_id is not null
    and duration_seconds > 0
)

select * from cleaned