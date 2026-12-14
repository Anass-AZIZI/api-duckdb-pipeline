from pathlib import Path
import duckdb


def run_ingestion(output_dir: Path = Path("data/processed")) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    parquet_path = output_dir / "events.parquet"

    con = duckdb.connect()
    con.execute(
        """
        COPY (
            SELECT 1 AS event_id, 'page_view' AS event_type, 120 AS duration_ms
            UNION ALL
            SELECT 2 AS event_id, 'purchase' AS event_type, 450 AS duration_ms
            UNION ALL
            SELECT 3 AS event_id, 'page_view' AS event_type, 80 AS duration_ms
        ) TO ? (FORMAT PARQUET)
        """,
        [str(parquet_path)],
    )

    summary = con.execute(
        """
        SELECT event_type, COUNT(*) AS total_events, AVG(duration_ms) AS avg_ms
        FROM read_parquet(?)
        GROUP BY event_type
        ORDER BY total_events DESC
        """,
        [str(parquet_path)],
    ).fetchall()

    print("Ingestion summary:", summary)
    return parquet_path


if __name__ == "__main__":
    run_ingestion()
