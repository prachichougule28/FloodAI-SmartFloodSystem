from database import get_connection

def generate_features(current_water_level):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT water_level
        FROM water_readings
        ORDER BY id DESC
        LIMIT 3
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    levels = [row[0] for row in rows]

    if len(levels) == 0:

        rate_of_rise = 0
        level_change = 0
        rolling_avg_3 = current_water_level

    else:

        previous_level = levels[0]

        rate_of_rise = (
            current_water_level
            - previous_level
        )

        level_change = (
            current_water_level
            - levels[-1]
        )

        rolling_avg_3 = (
            sum(levels)
            + current_water_level
        ) / (len(levels) + 1)

    return (
        rate_of_rise,
        level_change,
        rolling_avg_3
    )