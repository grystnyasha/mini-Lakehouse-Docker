from __future__ import annotations

import re
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TRINO_CLI = ["docker", "compose", "exec", "-T", "trino", "trino", "--server", "http://localhost:8080", "--output-format", "ALIGNED"]
PSQL = ["docker", "compose", "exec", "-T", "postgres", "sh", "-lc", "PGPASSWORD=iceberg psql -U iceberg -d iceberg"]


def run(cmd: list[str], *, input_text: str | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        cmd,
        input=input_text,
        text=True,
        capture_output=True,
    )
    if check and result.returncode != 0:
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        raise SystemExit(result.returncode)
    return result


def http_ok(url: str) -> None:
    with urllib.request.urlopen(url, timeout=10) as response:
        if response.status >= 400:
            raise RuntimeError(f"{url} returned HTTP {response.status}")


def tcp_ok(host: str, port: int) -> None:
    with socket.create_connection((host, port), timeout=10):
        return


def wait_for_services() -> None:
    print("Starting containers...")
    run(["docker", "compose", "up", "-d"])
    print("Waiting for services to become ready...")
    for _ in range(180):
        try:
            http_ok("http://localhost:9000/minio/health/ready")
            http_ok("http://localhost:8080/v1/info")
            tcp_ok("localhost", 5432)
            run(["docker", "compose", "exec", "-T", "postgres", "pg_isready", "-U", "iceberg", "-d", "iceberg"])
            return
        except Exception:
            time.sleep(2)
    raise SystemExit("Services did not become ready in time.")


def trino(sql: str) -> str:
    result = run(TRINO_CLI + ["--execute", sql])
    return result.stdout.strip()


def postgres(sql: str) -> str:
    result = run(PSQL, input_text=sql)
    return result.stdout.strip()


def main() -> int:
    wait_for_services()

    print("Creating Iceberg schema and table...")
    trino("CREATE SCHEMA IF NOT EXISTS iceberg.demo")
    trino("DROP TABLE IF EXISTS iceberg.demo.orders")
    trino(
        "CREATE TABLE iceberg.demo.orders ("
        "order_id BIGINT, customer_id INTEGER, amount DOUBLE, created_at TIMESTAMP(3)"
        ") WITH (format = 'PARQUET')"
    )

    print("Inserting the first batch...")
    trino(
        "INSERT INTO iceberg.demo.orders (order_id, customer_id, amount, created_at) VALUES "
        "(1, 101, 120.50, CAST(current_timestamp AS TIMESTAMP(3))),"
        "(2, 102, 89.90, CAST(current_timestamp AS TIMESTAMP(3))),"
        "(3, 103, 240.00, CAST(current_timestamp AS TIMESTAMP(3)))"
    )

    snapshot_output = trino(
        'SELECT snapshot_id FROM iceberg.demo."orders$snapshots" ORDER BY committed_at DESC LIMIT 1'
    )
    match = re.search(r"^\s*(\d{5,})\s*$", snapshot_output, flags=re.MULTILINE)
    if not match:
        raise SystemExit(f"Could not parse snapshot id from output:\n{snapshot_output}")
    snapshot_id = match.group(1)
    print(f"Captured snapshot id: {snapshot_id}")

    print("Inserting the second batch...")
    trino(
        "INSERT INTO iceberg.demo.orders (order_id, customer_id, amount, created_at) VALUES "
        "(4, 101, 15.00, CAST(current_timestamp AS TIMESTAMP(3)))"
    )

    print("Running federated JOIN...")
    join_result = trino(
        "SELECT o.order_id, o.amount, c.customer_name, c.city "
        "FROM iceberg.demo.orders o "
        "JOIN postgres.public.customers c ON o.customer_id = c.customer_id "
        "ORDER BY o.order_id"
    )
    print(join_result)

    print("Running time travel query...")
    time_travel_result = trino(
        f"SELECT order_id, customer_id, amount FROM iceberg.demo.orders FOR VERSION AS OF {snapshot_id} ORDER BY order_id"
    )
    print(time_travel_result)

    print("\nDone. Open MinIO UI at http://localhost:9001 and Trino UI at http://localhost:8080.")
    print("MinIO credentials: minioadmin / minioadmin")
    print("Postgres credentials: iceberg / iceberg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
