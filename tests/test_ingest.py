from pathlib import Path
from src.ingest import run_ingestion


def test_run_ingestion_creates_parquet(tmp_path: Path):
    output = run_ingestion(output_dir=tmp_path)
    assert output.exists()
    assert output.suffix == ".parquet"
