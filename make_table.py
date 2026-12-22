#!/usr/bin/env python3
"""Compare all runs with their reference, write table_of_all_test_cases.md and print the summary.

restraint                  right: forces of all atoms agree with central differences of the energy
metadynamics, constraint   right: the 100 steps finish and all atoms follow the run with SIGN F and ATOMS A B. The signed and the
                           unsigned distance and both orders of the atoms describe the same physics, because the distance does not
                           pass 0 in these runs. same_plane (SIGN F has no derivative there): ATOMS A B and ATOMS B A agree.
                           constraint also: the variable keeps its start value.
SIGN T with two or three axes is not valid (manual). right: CP2K stops.
"""
import pathlib
import re
from make_inputs import AXES, LENGTH, METHODS, SYSTEMS, TIMES_NEXT_CELL, cases, cell_vectors

FORCE_TOLERANCE = 1.0E-6  # hartree/bohr, largest error of one force component
POSITION_TOLERANCE = 1.0E-6  # Angstrom, after 100 steps
VALUE_TOLERANCE = 1.0E-6  # Angstrom, constrained variable
STEPS = 100
LABELS = {"current_master": "current CP2K master", "with_fix": "with the fix"}
HERE = pathlib.Path(__file__).resolve().parent


def trajectory(folder, name):
    """Positions of the 12 atoms for every step"""
    path = folder / f"{name}-pos-1.xyz"
    lines = path.read_text().split("\n") if path.exists() else []
    return [[[float(x) for x in line.split()[1:4]] for line in lines[i + 2:i + 14]] for i in range(0, len(lines) - 13, 14)]


def largest_deviation(a, b):
    values = [abs(x - y) for p, q in zip(a, b) for r, s in zip(p, q) for x, y in zip(r, s)]
    return float("inf") if len(a) != len(b) or any(x != x for x in values) else max(values, default=float("inf"))


def constrained_value(frame, system, axis):
    members = ((0, 1, 2), (3, 4, 5)) if system == "centres" else ((0,), (3,))
    a, b = ([sum(frame[i][k] for i in m) / len(m) for k in range(3)] for m in members)
    shift = [sum(n * v[k] for n, v in zip(TIMES_NEXT_CELL.get(system, (0, 0, 0)), cell_vectors(system))) for k in range(3)]
    return sum(((a[k] - b[k] + shift[k]) * AXES[axis][k])**2 for k in range(3))**0.5


def judge(folder, name, method, system, axis, sign, order):
    exit_file = folder / f"{name}.exit"
    if not exit_file.exists():
        return False, "not run"
    code = int(exit_file.read_text().split()[0])
    output = "".join(p.read_text(errors="replace") for p in (folder / f"{name}.out", folder / f"{name}.stdout") if p.exists())
    if sign == "signed" and len(axis) > 1:
        return ("SIGN needs a single axis" in output, "stops: SIGN needs a single axis" if "SIGN needs a single axis" in output
                else "runs, the variable is never computed")
    if code == 124:
        return False, "hangs (stopped after 60 s)"
    if method == "restraint":
        rows = re.findall(r"^ *DEBUG\|\s+\d+\s+[xyz]\s+(\S+)\s+(\S+)", output, re.M)
        if code != 0 or len(rows) < 36:
            return False, f"stops (exit code {code})"
        error = max((abs(float(a) - float(b)) if a.upper() != "NAN" and b.upper() != "NAN" else float("inf")) for a, b in rows)
        return error < FORCE_TOLERANCE, f"largest force error {error:.1e}"
    frames = trajectory(folder, name)
    if code != 0 or len(frames) != STEPS + 1:
        return False, f"stops after {max(len(frames) - 1, 0)} steps"
    other = f"{method}__{system}__{axis}__signed__AB" if system == "same_plane" else f"{method}__{system}__{axis}__unsigned__AB"
    if other == name:
        other = other[:-2] + "BA"
    deviation = largest_deviation(frames, trajectory(folder, other))
    right, text = deviation < POSITION_TOLERANCE, f"largest deviation of the positions {deviation:.1e}"
    if method == "constraint":
        values = [constrained_value(f, system, axis) for f in frames]
        change = max(abs(v - values[0]) for v in values)
        right, text = right and change < VALUE_TOLERANCE, text + f", change of the variable {change:.1e}"
    return right, text


def main():
    folders = {label: HERE / f"outputs_{label}_np1" for label in LABELS if (HERE / f"outputs_{label}_np1").is_dir()}
    result = {(label, name): judge(folder, name, *case) for label, folder in folders.items() for name, case in cases()}
    classes = {"SIGN F": lambda c: c[3] == "unsigned",
               "SIGN T, A - B positive": lambda c: c[3] == "signed" and len(c[2]) == 1 and c[1] != "same_plane" and (c[4] == "AB") == (c[2] == "Y"),
               "SIGN T, A - B negative": lambda c: c[3] == "signed" and len(c[2]) == 1 and c[1] != "same_plane" and (c[4] == "AB") != (c[2] == "Y"),
               "SIGN T, starts at 0": lambda c: c[1] == "same_plane",
               "SIGN T with two or three axes": lambda c: c[3] == "signed" and len(c[2]) > 1}
    head = " | ".join(LABELS[label] for label in folders)
    summary = [f"| method | variable | runs | {head} |", "|---|---|---|" + "---|" * len(folders)]
    for method in METHODS + ("all",):
        for text, belongs in (classes.items() if method != "all" else {"all": lambda c: True}.items()):
            names = [n for n, c in cases() if method in (c[0], "all") and belongs(c)]
            summary.append(f"| {method} | {text} | {len(names)} | " + " | ".join(str(sum(not result[l, n][0] for n in names)) for l in folders) + " |")
    table = ["# All test cases", "", "Number of wrong runs", ""] + summary + ["", "Forces in hartree/bohr, positions and distances in Angstrom.", "",
             f"| method | system | AXIS | SIGN | ATOMS | {head} |", "|---|---|---|---|---|" + "---|" * len(folders)]
    for name, (method, system, axis, sign, order) in cases():
        row = " | ".join(("right: " if result[l, name][0] else "**wrong**: ") + result[l, name][1] for l in folders)
        table.append(f"| {method} | {system} | {axis} | {'T' if sign == 'signed' else 'F'} | {order[0]} {order[1]} | {row} |")
    (HERE / "table_of_all_test_cases.md").write_text("\n".join(table) + "\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
