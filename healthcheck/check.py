from __future__ import annotations

import socket
import subprocess
import sys
import urllib.request


def http_ok(url: str) -> None:
    with urllib.request.urlopen(url, timeout=10) as response:
        if response.status >= 400:
            raise RuntimeError(f"{url} returned HTTP {response.status}")


def tcp_ok(host: str, port: int) -> None:
    with socket.create_connection((host, port), timeout=10):
        return


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def main() -> int:
    http_ok("http://localhost:9000/minio/health/ready")
    http_ok("http://localhost:8080/v1/info")
    tcp_ok("localhost", 5432)
    run(["docker", "compose", "exec", "-T", "postgres", "pg_isready", "-U", "iceberg", "-d", "iceberg"])
    print("All service checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
