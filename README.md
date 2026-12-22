# CP2K: collective variable `DISTANCE` with `AXIS` and `SIGN`

## What is wrong

With `AXIS X` (`Y`, `Z`) and `SIGN` the variable is the coordinate difference of two points, which can be negative. Its derivative is 1 for the first point and -1 for the second. The current CP2K master divides the difference by its absolute value, so the derivative has the wrong sign for negative values and is NaN for 0. Restraints push away from the requested value, the hills of metadynamics attract, and with a constraint the coordinate difference jumps by a cell length in every MD step. `SIGN` with two or three axes is not allowed by the manual, but the run did not stop and the variable was never computed.

## Test set

`make_inputs.py` writes all 354 inputs. The set was fixed before the first run and nothing was removed. Four flexible H2O molecules with a simple force field; the variable is the distance between two of them:

- method: restraint (forces against central differences of the energy), metadynamics and constraint (100 MD steps);
- system: two O atoms, the same across the cell boundary, the same in a triclinic cell, centres of two molecules, two O atoms with the same coordinate along the axis (`same_plane`, only `SIGN` with one axis: the distance without sign has no derivative at 0);
- all seven values of `AXIS`, with and without `SIGN`, both orders of the atoms (`ATOMS A B` and `ATOMS B A`).

## What counts as right

The criteria are at the top of `make_table.py`. Restraint: every force component agrees with the central difference within 1e-6 hartree/bohr. Metadynamics and constraint: all atoms follow the run without `SIGN` within 1e-6 angstrom for all 100 steps (the distance does not pass 0, so both describe the same physics); for `same_plane` both orders of the atoms agree; a constrained variable keeps its value within 1e-6 angstrom. `SIGN` with two or three axes: CP2K stops with a message.

## Result (number of wrong runs)

| method | variable | runs | current CP2K master | with the fix |
|---|---|---|---|---|
| restraint | SIGN F | 56 | 0 | 0 |
| restraint | SIGN T, A - B positive | 12 | 0 | 0 |
| restraint | SIGN T, A - B negative | 12 | 12 | 0 |
| restraint | SIGN T, starts at 0 | 6 | 6 | 0 |
| restraint | SIGN T with two or three axes | 32 | 32 | 0 |
| metadynamics | SIGN F | 56 | 0 | 0 |
| metadynamics | SIGN T, A - B positive | 12 | 0 | 0 |
| metadynamics | SIGN T, A - B negative | 12 | 12 | 0 |
| metadynamics | SIGN T, starts at 0 | 6 | 6 | 0 |
| metadynamics | SIGN T with two or three axes | 32 | 32 | 0 |
| constraint | SIGN F | 56 | 0 | 0 |
| constraint | SIGN T, A - B positive | 12 | 0 | 0 |
| constraint | SIGN T, A - B negative | 12 | 12 | 0 |
| constraint | SIGN T, starts at 0 | 6 | 6 | 0 |
| constraint | SIGN T with two or three axes | 32 | 32 | 0 |
| all | all | 354 | 150 | 0 |

All runs are in `table_of_all_test_cases.md`.

## Files

- `run_all.sh <cp2k.psmp> <label> <cores>`: runs the inputs on 1 MPI rank, output in `outputs_<label>_np1/` (`.exit`: exit code and seconds).
- `outputs_<label>.tar.xz`: all outputs; unpack them before `make_table.py`.
- `neutral_paths.py`: account name and paths of the computer in the outputs were replaced by neutral words with this script.

## Versions

- `current_master`: the current CP2K master of 22 Dec 2026 (1f7d6e9); `with_fix`: the same with the fix.
- GCC 14.3, Open MPI, release build, one OpenMP thread.
