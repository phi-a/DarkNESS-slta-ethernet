"""Check the Gecko breakout in a disposable KiCad 10 project copy."""

import argparse
import json
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASE = "gecko-ethernet-breakout"
SCHEMATIC = BASE + ".kicad_sch"
BOARD = BASE + ".kicad_pcb"
RULES = BASE + ".kicad_dru"

# Each row is native J1400 pad P/N (J1), then Gecko contact P/N (J2).
PINS = {"A": (1, 2, 1, 2), "B": (3, 6, 4, 5), "C": (4, 5, 9, 10), "D": (7, 8, 6, 7)}
SECTIONS = ("MDI_", "MAG_", "ETH_MX")


def expected_nets(*, local_bypass=False):
    nets = {
        "/P10_SLTA_GND": ["J1.10", "C101.1"],
        "/PC2_GND": ["J2.3", "J2.8"],
        "/PHY_AVDD0_CT": ["J1.9", "T1.5", "T2.5", "T3.5", "T4.5"],
        "/CABLE_TERM_STAR": ["C101.2", "R101.2", "R102.2", "R103.2", "R104.2"],
    }
    if local_bypass:
        nets["/P10_SLTA_GND"] += ["C102.1", "C103.1"]
        nets["/PHY_AVDD0_CT"] += ["C102.2", "C103.2"]
    for i, (ch, (jp, jn, gp, gn)) in enumerate(PINS.items(), 1):
        nets[f"/MDI_{ch}_P"] = [f"J1.{jp}", f"T{i}.1"]
        nets[f"/MDI_{ch}_N"] = [f"J1.{jn}", f"T{i}.2"]
        nets[f"/MAG_{ch}_P"] = [f"T{i}.6", f"L{i}.1"]
        nets[f"/MAG_{ch}_N"] = [f"T{i}.7", f"L{i}.4"]
        nets[f"/ETH_MX{ch}_P"] = [f"L{i}.2", f"J2.{gp}"]
        nets[f"/ETH_MX{ch}_N"] = [f"L{i}.3", f"J2.{gn}"]
        nets[f"/LINE_CT_{ch}"] = [f"T{i}.3", f"T{i}.4", f"R{100+i}.1"]
    return nets


def check_netlist(path, *, local_bypass=False):
    expected = expected_nets(local_bypass=local_bypass)
    netlist = ET.parse(path)
    # The assembly project splits J1 into ten individually placed terminals.
    # Only accept a complete set so a mix of grouped and single pins fails.
    terminals = {f"P{i}.1": f"J1.{i}" for i in range(1, 11)}
    pins = [p.attrib["ref"] + "." + p.attrib["pin"]
            for p in netlist.findall("./nets/net/node") if p.attrib["ref"].startswith("P")]
    aliases = terminals if local_bypass and sorted(pins) == sorted(terminals) else {}
    actual = {}
    for net in netlist.findall("./nets/net"):
        name = net.attrib["name"]
        if name in actual:
            raise ValueError(f"Duplicate net {name}")
        nodes = [p.attrib["ref"] + "." + p.attrib["pin"] for p in net.findall("node")]
        actual[name] = [aliases.get(node, node) for node in nodes]
    for name in sorted(expected.keys() | actual.keys()):
        want, got = expected.get(name), actual.get(name)
        if not want or not got or sorted(want) != sorted(got):
            raise ValueError(f"{name} expected {want}, found {got}")
    print(f"Matched {len(actual)} nets and {sum(map(len, actual.values()))} pins.")


def measure(work, run):
    # An intentionally impossible limit makes KiCad report each native length.
    # Apply it only after the original project rules have passed on this copy.
    signals = {f"/{part}{ch}_{leg}" for part in SECTIONS for ch in PINS for leg in "PN"}
    condition = " || ".join(f"A.NetName == '{net}'" for net in sorted(signals))
    with (work / RULES).open("a", encoding="utf-8") as rules:
        rules.write(f'\n(rule "Length probe" (condition "{condition}")'
                    ' (constraint length (max 0.000001mm)))\n')
    probe = run("length-probe.json", "pcb", "drc", "--format", "json", "--units", "mm", BOARD)
    data = json.loads(probe.read_bytes())
    lengths = {}
    for issue in data["violations"]:
        match = re.search(r"Length probe.*actual ([0-9.]+) mm", issue["description"])
        names = {name for item in issue["items"]
                 for name in re.findall(r"\[(/[^\]]+)\]", item["description"])}
        if issue["type"] != "length_out_of_range" or not match or len(names) != 1:
            raise ValueError(f"Unexpected length probe result: {issue['description']}")
        name = names.pop()
        if name not in signals or name in lengths:
            raise ValueError(f"Unexpected or duplicate length for {name}")
        lengths[name] = Decimal(match[1])
    if lengths.keys() != signals or data["unconnected_items"] or data["schematic_parity"]:
        raise ValueError(f"Incomplete length probe. Inspect {probe}")
    return lengths


def length_table(lengths):
    lines = ["KiCad routed lengths in mm. Channel sums exclude component and harness delays.",
             "Cumulative N-P is informational. Only the local skew rules apply.",
             "Pair   Section                 P          N        N-P"]
    for ch in PINS:
        p_total = n_total = Decimal(0)
        for part in SECTIONS:
            p, n = (lengths[f"/{part}{ch}_{leg}"] for leg in "PN")
            lines.append(f"{ch:6} {part + ch:15} {p:10.4f} {n:10.4f} {n-p:+10.4f}")
            p_total += p
            n_total += n
        lines.append(f"{ch:6} {'MDI+MAG+ETH':15} {p_total:10.4f} {n_total:10.4f} {n_total-p_total:+10.4f}")
    return "\n".join(lines) + "\n"


def check(source, cli):
    report = ROOT / "reports" / "check"
    if source != ROOT / "kicad":
        report /= source.name
    report.mkdir(parents=True, exist_ok=True)
    print(f"Checking {source}\nReports in {report}")
    with tempfile.TemporaryDirectory() as tmp, (report / "kicad.log").open("wb") as log:
        work = Path(tmp)
        for filename in (SCHEMATIC, BOARD, RULES, BASE + ".kicad_pro",
                         "fp-lib-table", "sym-lib-table", "GeckoV3.kicad_sym"):
            shutil.copyfile(source / filename, work / filename)
        shutil.copytree(source / "GeckoV3.pretty", work / "GeckoV3.pretty")

        def run(filename, *args):
            # Read only files from this run, even if old reports still exist.
            output = work / filename
            result = subprocess.run([cli, *args, "--output", output], cwd=work,
                                    stdout=log, stderr=subprocess.STDOUT)
            if output.is_file():
                shutil.copyfile(output, report / filename)
            if result.returncode or not output.is_file():
                raise ValueError(f"KiCad {' '.join(args[:2])} exited {result.returncode}. "
                                 f"Inspect {report / filename} and {log.name}")
            return output

        flags = ("--format", "json", "--severity-all", "--exit-code-violations")
        run("erc.json", "sch", "erc", *flags, SCHEMATIC)
        drc = run("drc.json", "pcb", "drc", *flags, "--refill-zones",
                  "--schematic-parity", "--all-track-errors", BOARD)
        version = json.loads(drc.read_bytes())["kicad_version"]
        if not version.startswith("10."):
            raise ValueError(f"Expected KiCad 10, found {version}")
        print(f"KiCad {version} ERC, DRC, connectivity and schematic parity passed.")
        project = json.loads((work / (BASE + ".kicad_pro")).read_bytes())
        status = project.get("text_variables", {}).get("DESIGN_STATUS", "")
        local_bypass = status.startswith("V3.2V ")
        check_netlist(run("netlist.xml", "sch", "export", "netlist", "--format", "kicadxml", SCHEMATIC),
                      local_bypass=local_bypass)
        table = length_table(measure(work, run))
        (report / "lengths.txt").write_text(table, encoding="ascii")
        print(table, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-dir", type=Path, default=ROOT / "kicad")
    parser.add_argument("--kicad-cli", default=shutil.which("kicad-cli") or
                        r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe")
    args = parser.parse_args()
    try:
        check(args.project_dir.resolve(), args.kicad_cli)
    except (OSError, ValueError, KeyError, ET.ParseError) as exc:
        parser.exit(1, f"Check failed: {exc}\n")
