#!/usr/bin/env python3
"""Generate a synthetic Contoso Retail server inventory for Azure Catalyst labs.

Default output is a CSV that matches the official Azure Migrate import template
exactly (27 columns, starred mandatory fields) so that it imports without errors
and contains utilization data for performance-based sizing.

    python generate-inventory.py --servers 50 --seed 42 --out contoso-50.csv

The --format servicenow option emits a CMDB-style export with ServiceNow-like
column names, intended for the AI inventory-export import (preview) bonus.
The --format webapps option emits a matching web app export (IIS and Tomcat sites
linked to host servers) so that web apps appear in inventory and code insights
from GitHub Copilot modernization can be attached to them.

    python generate-inventory.py --format servicenow --out contoso-servicenow.csv
    python generate-inventory.py --format webapps --out contoso-webapps.csv

Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import csv
import random
import sys
from dataclasses import dataclass

TEMPLATE_HEADER = [
    "*Server name", "IP addresses", "*Cores", "*Memory (In MB)", "*OS name",
    "OS version", "OS architecture", "Server type", "Hypervisor",
    "CPU utilization percentage", "Memory utilization percentage",
    "Network adapters", "Network In throughput", "Network Out throughput",
    "Boot type", "Number of disks", "Storage in use (In GB)",
    "Disk 1 size (In GB)", "Disk 1 read throughput (MB per second)",
    "Disk 1 write throughput (MB per second)",
    "Disk 1 read ops (operations per second)",
    "Disk 1 write ops (operations per second)",
    "Disk 2 size (In GB)", "Disk 2 read throughput (MB per second)",
    "Disk 2 write throughput (MB per second)",
    "Disk 2 read ops (operations per second)",
    "Disk 2 write ops (operations per second)",
]

# (OS name string that Azure Migrate recognizes, version, is_end_of_support)
WINDOWS = {
    "2012r2": ("Windows Server 2012 R2", "6.3.9600", True),
    "2016": ("Windows Server 2016", "10.0.14393", False),
    "2019": ("Windows Server 2019", "10.0.17763", False),
    "2022": ("Windows Server 2022", "10.0.20348", False),
}
LINUX = {
    "rhel7": ("Red Hat Enterprise Linux 7", "7.9", True),
    "rhel8": ("Red Hat Enterprise Linux 8", "8.8", False),
    "rhel9": ("Red Hat Enterprise Linux 9", "9.3", False),
    "ubuntu20": ("Ubuntu Linux", "20.04", False),
    "ubuntu22": ("Ubuntu Linux", "22.04", False),
    "sles12": ("SUSE Linux Enterprise 12", "12 SP5", False),
}


@dataclass(frozen=True)
class Tier:
    app: str          # application slug used in the server name
    tier: str         # tier slug used in the server name
    count: int        # how many servers of this tier (scaled by --servers)
    subnet: int       # third octet
    cores: tuple[int, ...]
    mem_gb: tuple[int, ...]
    os_pool: tuple[str, ...]
    cpu: tuple[int, int]     # utilization range
    mem: tuple[int, int]
    disk1: tuple[int, ...]
    disk2: tuple[int, ...]   # empty tuple => single disk
    storage_gb: tuple[int, int]
    physical_chance: float = 0.0
    hyperv_chance: float = 0.1
    environment: str = "Production"
    criticality: str = "Medium"


# A 50-server baseline estate. Counts are scaled proportionally by --servers.
ESTATE: list[Tier] = [
    Tier("webstore", "web", 6, 1, (4,), (8,), ("2016", "2019", "2022"), (15, 35), (40, 60), (128,), (), (40, 80), criticality="High"),
    Tier("webstore", "app", 4, 2, (8,), (16,), ("2019", "2022"), (25, 50), (50, 70), (128,), (256,), (150, 260), criticality="High"),
    Tier("webstore", "sql", 2, 3, (16,), (64,), ("2016", "2019"), (30, 55), (65, 85), (128,), (1024,), (600, 900), criticality="High"),
    Tier("erp", "app", 3, 5, (16,), (32,), ("2016",), (35, 55), (60, 80), (128,), (512,), (400, 600), criticality="High"),
    Tier("erp", "sql", 1, 5, (24,), (128,), ("2016",), (40, 60), (70, 88), (128,), (2048,), (1500, 1900), criticality="High"),
    Tier("hr", "app", 2, 6, (4,), (8,), ("2012r2",), (8, 20), (35, 55), (128,), (), (50, 90), criticality="Medium"),
    Tier("hr", "sql", 1, 6, (8,), (32,), ("2012r2",), (10, 25), (45, 65), (128,), (512,), (300, 450), criticality="Medium"),
    Tier("bi", "app", 2, 7, (8,), (32,), ("2019", "2022"), (40, 70), (55, 75), (128,), (1024,), (600, 900), criticality="Medium"),
    Tier("bi", "sql", 1, 7, (16,), (64,), ("2019",), (45, 65), (60, 80), (128,), (2048,), (1200, 1800), criticality="Medium"),
    Tier("intranet", "web", 2, 8, (4,), (8,), ("2016", "2019"), (5, 15), (30, 45), (128,), (), (40, 70), criticality="Low"),
    Tier("intranet", "sql", 1, 8, (8,), (32,), ("2016",), (8, 18), (40, 55), (128,), (512,), (200, 350), criticality="Low"),
    Tier("lnx", "api", 6, 4, (4, 8), (8, 16), ("rhel7", "rhel8", "rhel9"), (20, 45), (45, 65), (128, 256), (), (40, 120), criticality="High"),
    Tier("lnx", "web", 4, 4, (2, 4), (4, 8), ("ubuntu20", "ubuntu22"), (10, 30), (35, 55), (64,), (), (20, 50), criticality="Medium"),
    Tier("lnx", "sap", 2, 9, (16,), (128,), ("sles12",), (30, 50), (60, 80), (128,), (2048,), (1200, 1700), criticality="High"),
    Tier("infra", "dc", 2, 0, (4,), (8,), ("2019", "2022"), (5, 12), (30, 45), (128,), (), (40, 60), hyperv_chance=0.5, criticality="High"),
    Tier("infra", "file", 2, 0, (4,), (16,), ("2012r2", "2016"), (8, 18), (35, 50), (128,), (4096,), (2500, 3500), physical_chance=0.8, criticality="Medium"),
    Tier("infra", "print", 1, 0, (2,), (4,), ("2012r2",), (2, 6), (25, 35), (64,), (), (15, 25), criticality="Low"),
    Tier("infra", "backup", 1, 0, (8,), (32,), ("2019",), (15, 40), (40, 60), (128,), (4096,), (3000, 3900), physical_chance=1.0, criticality="Medium"),
    Tier("dev", "app", 4, 10, (4,), (8,), ("2022", "ubuntu22", "rhel9"), (3, 12), (25, 40), (128,), (), (30, 70), environment="Development", criticality="Low"),
    Tier("test", "app", 3, 11, (4,), (8,), ("2019", "ubuntu22"), (4, 15), (25, 45), (128,), (), (30, 70), environment="Test", criticality="Low"),
]

BASELINE_TOTAL = sum(t.count for t in ESTATE)


def scale_counts(target: int) -> list[int]:
    """Scale tier counts to the requested total while keeping every tier >= 1."""
    raw = [max(1, round(t.count * target / BASELINE_TOTAL)) for t in ESTATE]
    diff = target - sum(raw)
    order = sorted(range(len(ESTATE)), key=lambda i: -ESTATE[i].count)
    i = 0
    while diff != 0:
        idx = order[i % len(order)]
        if diff > 0:
            raw[idx] += 1
            diff -= 1
        elif raw[idx] > 1:
            raw[idx] -= 1
            diff += 1
        i += 1
    return raw


def build_servers(total: int, seed: int) -> list[dict]:
    rng = random.Random(seed)
    servers: list[dict] = []
    counts = scale_counts(total)
    for tier, n in zip(ESTATE, counts):
        for k in range(1, n + 1):
            os_key = rng.choice(tier.os_pool)
            os_name, os_ver, eos = (WINDOWS | LINUX)[os_key]
            is_win = os_key in WINDOWS
            physical = rng.random() < tier.physical_chance
            hypervisor = "" if physical else ("Hyper-V" if rng.random() < tier.hyperv_chance else "VMware")
            cores = rng.choice(tier.cores)
            mem_mb = rng.choice(tier.mem_gb) * 1024
            cpu = rng.randint(*tier.cpu)
            mem = rng.randint(*tier.mem)
            disk1 = rng.choice(tier.disk1)
            disk2 = rng.choice(tier.disk2) if tier.disk2 else None
            storage = rng.randint(*tier.storage_gb)
            boot = "BIOS" if os_key in ("2012r2", "rhel7", "sles12") or physical else rng.choice(["UEFI", "UEFI", "BIOS"])
            name = f"contoso-{tier.app}-{tier.tier}-{k:02d}.contoso.local"
            ip = f"10.10.{tier.subnet}.{10 + len([s for s in servers if s['subnet'] == tier.subnet])}"
            net_in = max(1, round(cpu * rng.uniform(0.2, 0.6)))
            net_out = max(1, round(cpu * rng.uniform(0.2, 0.8)))
            servers.append({
                "name": name, "ip": ip, "cores": cores, "mem_mb": mem_mb,
                "os_name": os_name, "os_ver": os_ver, "is_win": is_win, "eos": eos,
                "physical": physical, "hypervisor": hypervisor, "cpu": cpu, "mem": mem,
                "nics": 2 if tier.tier in ("sql", "sap", "file", "backup") else 1,
                "net_in": net_in, "net_out": net_out, "boot": boot,
                "disk1": disk1, "disk2": disk2, "storage": storage,
                "d1_rt": max(1, round(cpu * 0.2)), "d1_wt": max(1, round(cpu * 0.12)),
                "d1_rops": cpu * 3, "d1_wops": cpu * 2,
                "d2_rt": (max(5, round(cpu * 1.2)) if disk2 else None),
                "d2_wt": (max(4, round(cpu * 0.9)) if disk2 else None),
                "d2_rops": (cpu * 30 if disk2 else None), "d2_wops": (cpu * 20 if disk2 else None),
                "subnet": tier.subnet, "app": tier.app, "tier": tier.tier,
                "environment": tier.environment, "criticality": tier.criticality,
            })
    return servers


def _s(v) -> str:
    return "" if v is None else str(v)


def write_template_csv(servers: list[dict], out) -> None:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(TEMPLATE_HEADER)
    for s in servers:
        w.writerow([
            s["name"], s["ip"], s["cores"], s["mem_mb"], s["os_name"], s["os_ver"], "x64",
            "Physical" if s["physical"] else "Virtual", s["hypervisor"],
            s["cpu"], s["mem"], s["nics"], s["net_in"], s["net_out"], s["boot"],
            2 if s["disk2"] else 1, s["storage"],
            s["disk1"], s["d1_rt"], s["d1_wt"], s["d1_rops"], s["d1_wops"],
            _s(s["disk2"]), _s(s["d2_rt"]), _s(s["d2_wt"]), _s(s["d2_rops"]), _s(s["d2_wops"]),
        ])


SERVICENOW_HEADER = [
    "name", "fqdn", "ip_address", "os_name", "os_version", "cpu_cores", "memory_gb",
    "storage_used_gb", "total_disk_gb", "disk_count", "server_type", "virtualization_platform",
    "boot_type", "u_environment", "u_business_criticality", "u_application", "u_tier",
    "u_avg_cpu_pct", "u_avg_mem_pct", "install_status", "location",
]


def write_servicenow_csv(servers: list[dict], out) -> None:
    """CMDB-style export with self-describing column names (units in the header) so the AI import maps them without guessing."""
    w = csv.writer(out, lineterminator="\n")
    w.writerow(SERVICENOW_HEADER)
    for s in servers:
        total_disk = s["disk1"] + (s["disk2"] or 0)
        platform = "Physical server" if s["physical"] else f"{s['hypervisor']} virtual machine"
        w.writerow([
            s["name"].split(".")[0], s["name"], s["ip"], s["os_name"], s["os_ver"], s["cores"],
            s["mem_mb"] // 1024, s["storage"], total_disk, 2 if s["disk2"] else 1,
            "Physical" if s["physical"] else "Virtual", platform, s["boot"],
            s["environment"], s["criticality"], f"Contoso {s['app'].upper()}", s["tier"],
            s["cpu"], s["mem"], "Installed", "Contoso DC1",
        ])


WEBAPP_HEADER = [
    "web_app_name", "name", "fqdn", "ip_address", "web_server", "framework", "framework_version",
    "runtime", "bindings", "physical_path", "app_pool_or_context", "u_application",
    "u_environment", "u_business_criticality",
]

# Web apps hosted on the web/api tiers. Code insights in Azure Catalyst support ASP.NET and Java web apps.
WEBAPP_CATALOG = {
    ("webstore", "web"): ("ContosoWebStore", "IIS 10.0", "ASP.NET Core", "8.0", ".NET 8", "https://shop.contoso.com:443", r"D:\sites\webstore", "WebStoreAppPool"),
    ("intranet", "web"): ("ContosoIntranet", "IIS 10.0", "ASP.NET Framework", "4.8", ".NET Framework 4.8", "http://intranet.contoso.local:80", r"D:\sites\intranet", "IntranetAppPool"),
    ("lnx", "web"): ("ContosoPhotoAlbum", "Apache Tomcat 9.0", "Java Spring Boot", "2.7", "OpenJDK 11", "http://photos.contoso.com:8080", "/opt/tomcat/webapps/photoalbum", "/photoalbum"),
    ("lnx", "api"): ("ContosoCatalogApi", "Apache Tomcat 9.0", "Java Spring Boot", "2.7", "OpenJDK 11", "http://api.contoso.com:8080", "/opt/tomcat/webapps/catalog", "/catalog"),
}


def write_webapps_csv(servers: list[dict], out) -> None:
    """CMDB-style web app export for the AI inventory-export import (preview).

    One row per web app instance. The host server is identified by the same three columns used in
    the server export (name, fqdn, ip_address) so the AI import correlates the records instead of
    creating phantom servers. Upload together with the ServiceNow-style server export.
    """
    w = csv.writer(out, lineterminator="\n")
    w.writerow(WEBAPP_HEADER)
    for s in servers:
        entry = WEBAPP_CATALOG.get((s["app"], s["tier"]))
        if not entry:
            continue
        name, web_server, framework, fw_ver, runtime, binding, path, pool = entry
        w.writerow([
            name, s["name"].split(".")[0], s["name"], s["ip"], web_server, framework, fw_ver, runtime,
            binding, path, pool, f"Contoso {s['app'].upper()}", s["environment"], s["criticality"],
        ])


def validate(servers: list[dict]) -> None:
    names = [s["name"] for s in servers]
    assert len(names) == len(set(names)), "duplicate server names"
    assert len({s["ip"] for s in servers}) == len(servers), "duplicate IPs"
    for s in servers:
        assert 0 <= s["cpu"] <= 100 and 0 <= s["mem"] <= 100
        assert s["hypervisor"] in ("", "VMware", "Hyper-V")
        assert (s["hypervisor"] == "") == s["physical"]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--servers", type=int, default=50, help="number of servers to generate (default 50)")
    p.add_argument("--seed", type=int, default=42, help="random seed for reproducible output")
    p.add_argument("--format", choices=["template", "servicenow", "webapps"], default="template")
    p.add_argument("--out", default="-", help="output file (default stdout)")
    a = p.parse_args(argv)
    if a.servers < len(ESTATE):
        p.error(f"--servers must be at least {len(ESTATE)} (one per tier)")
    servers = build_servers(a.servers, a.seed)
    validate(servers)
    writer = {"template": write_template_csv, "servicenow": write_servicenow_csv, "webapps": write_webapps_csv}[a.format]
    if a.out == "-":
        writer(servers, sys.stdout)
    else:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            writer(servers, f)
        eos = sum(1 for s in servers if s["eos"])
        phys = sum(1 for s in servers if s["physical"])
        apps = len({s["app"] for s in servers})
        print(f"wrote {len(servers)} servers to {a.out} ({a.format}); "
              f"{apps} applications, {eos} end-of-support OS, {phys} physical", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
