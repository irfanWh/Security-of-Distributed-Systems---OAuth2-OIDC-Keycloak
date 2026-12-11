#!/usr/bin/env python3
"""Start only this repository's demo servers; never stop or overwrite foreign services.

Tracks only new launcher processes in .run, preserves Keycloak and user data.
"""
import argparse
import json
import os
from pathlib import Path
import platform
import socket
import subprocess
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".run"
SERVICES = [
    ("customer-service", 8081, ["mvn", "-B", "-ntp", "-pl", "backend/customer-service", "spring-boot:run"], ROOT),
    ("inventory-service", 8082, ["mvn", "-B", "-ntp", "-pl", "backend/inventory-service", "spring-boot:run"], ROOT),
    ("gateway-service", 8889, ["mvn", "-B", "-ntp", "-pl", "backend/gateway-service", "spring-boot:run"], ROOT),
]
ANGULAR = ("angular-client", 4200, ["npm", "start", "--", "--host", "127.0.0.1", "--port", "4200"], ROOT / "angular-client")


def port_pid(port):
    proc = subprocess.run(
        ["lsof", "-nP", f"-tiTCP:{port}", "-sTCP:LISTEN"],
        capture_output=True, text=True, check=False,
    )
    if proc.returncode == 0 and proc.stdout.strip():
        return int(proc.stdout.strip().splitlines()[0])
    return None


def ours(pid):
    args = subprocess.run(
        ["ps", "-ww", "-p", str(pid), "-o", "command="],
        capture_output=True, text=True, check=False,
    ).stdout
    if str(ROOT) in args:
        return True
    # npm/Angular CLI process names may omit their working directory.
    cwd = subprocess.run(
        ["lsof", "-a", "-p", str(pid), "-d", "cwd", "-Fn"],
        capture_output=True, text=True, check=False,
    ).stdout
    return str(ROOT) in cwd


def responsive(port, path):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=4) as response:
            return response.status == 200
    except (urllib.error.URLError, TimeoutError, ConnectionError):
        return False


def start(service, records):
    name, port, command, cwd = service
    endpoint = "/" if name == "angular-client" else "/actuator/health"
    pid = port_pid(port)
    if pid:
        if not ours(pid):
            raise RuntimeError(f"Port {port} already belongs to an unrelated process (PID {pid}); nothing stopped")
        if not responsive(port, endpoint):
            raise RuntimeError(f"{name} listens on port {port} but does not respond correctly")
        print(f"EXISTING_PROJECT_SERVICE_HEALTHY {name} :{port}", flush=True)
        return

    log_file = STATE / f"{name}.log"
    env = dict(os.environ)
    node24 = Path("/opt/homebrew/opt/node@24/bin")
    if node24.is_dir():
        env["PATH"] = str(node24) + os.pathsep + env.get("PATH", "")
    if not env.get("JAVA_HOME") and platform.system() == "Darwin":
        home = subprocess.check_output(["/usr/libexec/java_home", "-v", "21"], text=True).strip()
        env["JAVA_HOME"] = home

    with log_file.open("a") as output:
        process = subprocess.Popen(command, cwd=cwd, env=env,
                                   stdout=output, stderr=subprocess.STDOUT,
                                   start_new_session=True)
    records[name] = {"pid": process.pid, "port": port}
    (STATE / "services.json").write_text(json.dumps(records, indent=2) + "\n")

    for attempt in range(90):
        if responsive(port, endpoint):
            print(f"STARTED_PROJECT_SERVICE {name} :{port} PID {process.pid}", flush=True)
            return
        if process.poll() is not None:
            raise RuntimeError(f"{name} failed (exit {process.returncode}). See {log_file}")
        time.sleep(1.0)
    raise RuntimeError(f"Timed out starting {name}. See {log_file}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--angular", action="store_true", help="Start Angular as well as Spring")
    args = parser.parse_args()
    STATE.mkdir(exist_ok=True)
    path = STATE / "services.json"
    records = json.loads(path.read_text()) if path.exists() else {}
    for svc in SERVICES + ([ANGULAR] if args.angular else []):
        start(svc, records)
    print("ALL_REQUESTED_LAB_SERVICES_READY", flush=True)


if __name__ == "__main__":
    main()
