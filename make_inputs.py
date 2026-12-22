#!/usr/bin/env python3
"""Write inputs/<method>__<system>__<axis>__<sign>__<order>.inp and inputs/cases.txt.

Four flexible H2O molecules with a simple force field; the collective variable is the distance between two of them (A and B).
method  restraint      DEBUG run: forces against central differences of the energy, restraint 0.3 Angstrom away from the start value
        metadynamics   100 MD steps (NVE, 0.5 fs), one Gaussian hill every 10 steps
        constraint     100 MD steps (NVE, 0.5 fs), variable fixed at its start value
system  atoms          O atoms of A and B
        across         the same, B translated by cell vectors (the nearest images are the same)
        triclinic      as across, triclinic cell
        centres        centres of the molecules A and B
        same_plane     A and B have the same coordinate along the axis: the signed distance starts at 0
sign    signed (SIGN T), unsigned (SIGN F)
order   AB: ATOMS A B, BA: ATOMS B A (the signed distance changes its sign)
"""
import math
import pathlib

AXES = {"X": (1, 0, 0), "Y": (0, 1, 0), "Z": (0, 0, 1), "XY": (1, 1, 0), "XZ": (1, 0, 1), "YZ": (0, 1, 1), "XYZ": (1, 1, 1)}
METHODS = ("restraint", "metadynamics", "constraint")
SYSTEMS = ("atoms", "across", "triclinic", "centres", "same_plane")
TIMES_NEXT_CELL = {"across": (1, -1, 1), "triclinic": (1, -1, 1)}  # cell vectors added to B
LENGTH = 12.0
ANGLES = {"triclinic": (80.0, 75.0, 70.0)}

# water molecule and positions of the four O atoms (Angstrom)
OH = ((0.0, 0.0, 0.0), (0.7572, 0.5862, 0.0), (-0.7572, 0.5862, 0.0))
OXYGEN = [[4.0, 5.0, 4.5], [6.1, 3.2, 6.3], [9.6, 8.4, 2.1], [2.3, 9.7, 9.0]]
ROTATION = [(20.0, 40.0), (130.0, 75.0), (250.0, 10.0), (310.0, 100.0)]


def cell_vectors(system):
    alpha, beta, gamma = (math.radians(a) for a in ANGLES.get(system, (90.0, 90.0, 90.0)))
    cx = math.cos(beta)
    cy = (math.cos(alpha) - math.cos(beta) * math.cos(gamma)) / math.sin(gamma)
    vectors = ((1.0, 0.0, 0.0), (math.cos(gamma), math.sin(gamma), 0.0), (cx, cy, math.sqrt(1.0 - cx**2 - cy**2)))
    return [[LENGTH * x for x in v] for v in vectors]


def geometry(system, axis):
    """Positions of the 12 atoms, order O H H of each molecule; molecule 1 is A, molecule 2 is B"""
    oxygen = [list(o) for o in OXYGEN]
    if system == "same_plane":
        oxygen[1] = [a if on else b for a, b, on in zip(oxygen[0], oxygen[1], AXES[axis])]
    atoms = []
    for o, (phi, theta) in zip(oxygen, ROTATION):
        cp, sp = math.cos(math.radians(phi)), math.sin(math.radians(phi))
        ct, st = math.cos(math.radians(theta)), math.sin(math.radians(theta))
        for x, y, z in OH:
            y, z = ct * y - st * z, st * y + ct * z
            atoms.append([o[0] + cp * x - sp * y, o[1] + sp * x + cp * y, o[2] + z])
    shift = [sum(n * v[k] for n, v in zip(TIMES_NEXT_CELL.get(system, (0, 0, 0)), cell_vectors(system))) for k in range(3)]
    for atom in atoms[3:6]:
        for k in range(3):
            atom[k] += shift[k]
    return atoms


def start_value(system, axis):
    """Unsigned start value (Angstrom) and sign of A - B along the axis, from the nearest images"""
    atoms = geometry(system, axis)
    shift = [sum(n * v[k] for n, v in zip(TIMES_NEXT_CELL.get(system, (0, 0, 0)), cell_vectors(system))) for k in range(3)]
    members = ((0, 1, 2), (3, 4, 5)) if system == "centres" else ((0,), (3,))
    a, b = ([sum(atoms[i][k] for i in m) / len(m) for k in range(3)] for m in members)
    d = [(a[k] - b[k] + shift[k]) * AXES[axis][k] for k in range(3)]
    return math.sqrt(sum(x * x for x in d)), 1.0 if sum(d) >= 0.0 else -1.0


def cp2k_input(name, method, system, axis, sign, order):
    value, direction = start_value(system, axis)
    requested = value + 0.3
    if sign == "signed" and len(axis) == 1:
        requested *= direction if order == "AB" else -direction
    text = f"&GLOBAL\n  PRINT_LEVEL LOW\n  PROJECT {name}\n  RUN_TYPE {'DEBUG' if method == 'restraint' else 'MD'}\n&END GLOBAL\n\n"
    if method == "restraint":
        text += ("&DEBUG\n  DEBUG_DIPOLE F\n  DEBUG_FORCES T\n  DEBUG_POLARIZABILITY F\n  DEBUG_STRESS_TENSOR F\n  DX 0.001\n"
                 "  STOP_ON_MISMATCH F\n&END DEBUG\n\n")
    text += "&MOTION\n"
    if method == "metadynamics":
        text += ("  &FREE_ENERGY\n    &METADYN\n      DO_HILLS T\n      NT_HILLS 10\n      WW 1.0E-3\n      &METAVAR\n        COLVAR 1\n"
                 "        SCALE 0.2\n      &END METAVAR\n      &PRINT\n        &COLVAR\n          COMMON_ITERATION_LEVELS 3\n          &EACH\n"
                 "            MD 10\n          &END EACH\n        &END COLVAR\n      &END PRINT\n    &END METADYN\n  &END FREE_ENERGY\n")
    else:
        text += "  &CONSTRAINT\n    SHAKE_TOLERANCE 1.0E-9\n    &COLLECTIVE\n      COLVAR 1\n      INTERMOLECULAR\n"
        if method == "restraint":
            text += f"      TARGET [angstrom] {requested:.10f}\n      &RESTRAINT\n        K 0.05\n      &END RESTRAINT\n"
        text += "    &END COLLECTIVE\n  &END CONSTRAINT\n"
    if method != "restraint":
        text += "  &MD\n    ENSEMBLE NVE\n    STEPS 100\n    TEMPERATURE 100\n    TIMESTEP 0.5\n  &END MD\n"
        text += "  &PRINT\n    &RESTART OFF\n    &END RESTART\n    &RESTART_HISTORY OFF\n    &END RESTART_HISTORY\n    &TRAJECTORY\n      &EACH\n        MD 1\n      &END EACH\n    &END TRAJECTORY\n  &END PRINT\n"
    text += "&END MOTION\n\n&FORCE_EVAL\n  METHOD FIST\n  &MM\n    &FORCEFIELD\n"
    for kind in "OH":
        text += f"      &CHARGE\n        ATOM {kind}\n        CHARGE 0.0\n      &END CHARGE\n"
    text += ("      &BEND\n        ATOMS H O H\n        K 0.05\n        KIND HARMONIC\n        THETA0 [deg] 104.5\n      &END BEND\n"
             "      &BOND\n        ATOMS O H\n        K 0.2\n        KIND HARMONIC\n        R0 [angstrom] 0.9572\n      &END BOND\n      &NONBONDED\n")
    for pair, epsilon, sigma in (("O O", 78.0, 3.15), ("O H", 0.0, 2.0), ("H H", 0.0, 2.0)):
        text += (f"        &LENNARD-JONES\n          ATOMS {pair}\n          EPSILON [K_e] {epsilon}\n          RCUT [angstrom] 5.5\n"
                 f"          SIGMA [angstrom] {sigma}\n        &END LENNARD-JONES\n")
    text += "      &END NONBONDED\n    &END FORCEFIELD\n    &POISSON\n      &EWALD\n        EWALD_TYPE NONE\n      &END EWALD\n    &END POISSON\n  &END MM\n"
    text += "  &SUBSYS\n    &CELL\n"
    for label, vector in zip("ABC", cell_vectors(system)):
        text += f"      {label} " + " ".join(f"{x:.10f}" for x in vector) + "\n"
    a, b = (1, 2) if system == "centres" else (1, 4)
    text += f"    &END CELL\n    &COLVAR\n      &DISTANCE\n        ATOMS {f'{a} {b}' if order == 'AB' else f'{b} {a}'}\n        AXIS {axis}\n"
    text += f"        SIGN {'T' if sign == 'signed' else 'F'}\n"
    if system == "centres":
        for members in ("1 2 3", "4 5 6"):
            text += f"        &POINT\n          ATOMS {members}\n          TYPE GEO_CENTER\n        &END POINT\n"
    text += "      &END DISTANCE\n    &END COLVAR\n    &COORD\n"
    for element, (x, y, z) in zip("OHH" * 4, geometry(system, axis)):
        text += f"      {element} {x:.10f} {y:.10f} {z:.10f}\n"
    return text + ("    &END COORD\n    &TOPOLOGY\n      CONNECTIVITY GENERATE\n      &GENERATE\n        CREATE_MOLECULES T\n"
                   "      &END GENERATE\n    &END TOPOLOGY\n  &END SUBSYS\n&END FORCE_EVAL\n")


def cases():
    for method in METHODS:
        for system in SYSTEMS:
            for axis in AXES:
                for sign in ("unsigned", "signed"):
                    # an unsigned distance of 0 has no derivative
                    if system == "same_plane" and (sign == "unsigned" or len(axis) > 1):
                        continue
                    for order in ("AB", "BA"):
                        yield "__".join((method, system, axis, sign, order)), (method, system, axis, sign, order)


if __name__ == "__main__":
    folder = pathlib.Path(__file__).resolve().parent / "inputs"
    folder.mkdir(exist_ok=True)
    names = []
    for name, case in cases():
        (folder / f"{name}.inp").write_text(cp2k_input(name, *case))
        names.append(name)
    (folder / "cases.txt").write_text("\n".join(names) + "\n")
    print(len(names), "inputs")
