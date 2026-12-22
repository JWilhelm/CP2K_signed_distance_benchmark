# All test cases

Number of wrong runs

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

Forces in hartree/bohr, positions and distances in Angstrom.

| method | system | AXIS | SIGN | ATOMS | current CP2K master | with the fix |
|---|---|---|---|---|---|---|
| restraint | atoms | X | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | X | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | X | T | A B | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | atoms | X | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | Y | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | Y | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | Y | T | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | Y | T | B A | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | atoms | Z | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | Z | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | Z | T | A B | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | atoms | Z | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | XY | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | XY | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | XZ | F | A B | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | atoms | XZ | F | B A | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | atoms | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | YZ | F | A B | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | atoms | YZ | F | B A | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | atoms | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | XYZ | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | XYZ | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | atoms | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | atoms | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | X | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | X | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | X | T | A B | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | across | X | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | Y | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | Y | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | Y | T | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | Y | T | B A | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | across | Z | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | Z | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | Z | T | A B | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | across | Z | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | XY | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | XY | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | XZ | F | A B | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | across | XZ | F | B A | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | across | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | YZ | F | A B | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | across | YZ | F | B A | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | across | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | XYZ | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | XYZ | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | across | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | across | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | X | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | X | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | X | T | A B | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | triclinic | X | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | Y | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | Y | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | Y | T | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | Y | T | B A | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | triclinic | Z | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | Z | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | Z | T | A B | **wrong**: largest force error 1.1e-01 | right: largest force error 4.0e-08 |
| restraint | triclinic | Z | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | XY | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | XY | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | XZ | F | A B | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | triclinic | XZ | F | B A | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | triclinic | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | YZ | F | A B | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | triclinic | YZ | F | B A | right: largest force error 5.0e-08 | right: largest force error 5.0e-08 |
| restraint | triclinic | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | XYZ | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | XYZ | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | triclinic | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | triclinic | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | X | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | X | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | X | T | A B | **wrong**: largest force error 3.8e-02 | right: largest force error 4.0e-08 |
| restraint | centres | X | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | Y | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | Y | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | Y | T | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | Y | T | B A | **wrong**: largest force error 3.8e-02 | right: largest force error 4.0e-08 |
| restraint | centres | Z | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | Z | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | Z | T | A B | **wrong**: largest force error 3.8e-02 | right: largest force error 4.0e-08 |
| restraint | centres | Z | T | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XY | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XY | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | XZ | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XZ | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | YZ | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | YZ | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | XYZ | F | A B | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XYZ | F | B A | right: largest force error 4.0e-08 | right: largest force error 4.0e-08 |
| restraint | centres | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | centres | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| restraint | same_plane | X | T | A B | **wrong**: largest force error inf | right: largest force error 5.0e-08 |
| restraint | same_plane | X | T | B A | **wrong**: largest force error inf | right: largest force error 5.0e-08 |
| restraint | same_plane | Y | T | A B | **wrong**: largest force error inf | right: largest force error 4.0e-08 |
| restraint | same_plane | Y | T | B A | **wrong**: largest force error inf | right: largest force error 4.0e-08 |
| restraint | same_plane | Z | T | A B | **wrong**: largest force error inf | right: largest force error 4.0e-08 |
| restraint | same_plane | Z | T | B A | **wrong**: largest force error inf | right: largest force error 4.0e-08 |
| metadynamics | atoms | X | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | X | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | X | T | A B | **wrong**: largest deviation of the positions 1.8e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | X | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Y | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Y | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Y | T | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Y | T | B A | **wrong**: largest deviation of the positions 1.7e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Z | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Z | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Z | T | A B | **wrong**: largest deviation of the positions 2.5e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | Z | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XY | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XY | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | XZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | YZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | YZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | XYZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XYZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | atoms | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | atoms | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | X | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | X | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | X | T | A B | **wrong**: largest deviation of the positions 1.8e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | X | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Y | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Y | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Y | T | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Y | T | B A | **wrong**: largest deviation of the positions 1.7e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Z | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Z | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Z | T | A B | **wrong**: largest deviation of the positions 2.5e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | Z | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XY | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XY | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | XZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | YZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | YZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | XYZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XYZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | across | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | across | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | X | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | X | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | X | T | A B | **wrong**: largest deviation of the positions 1.8e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | X | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Y | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Y | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Y | T | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Y | T | B A | **wrong**: largest deviation of the positions 1.7e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Z | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Z | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Z | T | A B | **wrong**: largest deviation of the positions 2.5e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | Z | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XY | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XY | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | XZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | YZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | YZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | XYZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XYZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | triclinic | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | triclinic | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | X | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | X | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | X | T | A B | **wrong**: largest deviation of the positions 7.3e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | X | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Y | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Y | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Y | T | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Y | T | B A | **wrong**: largest deviation of the positions 4.6e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Z | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Z | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Z | T | A B | **wrong**: largest deviation of the positions 9.4e-01 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | Z | T | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XY | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XY | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | XZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | YZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | YZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | XYZ | F | A B | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XYZ | F | B A | right: largest deviation of the positions 0.0e+00 | right: largest deviation of the positions 0.0e+00 |
| metadynamics | centres | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | centres | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| metadynamics | same_plane | X | T | A B | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00 |
| metadynamics | same_plane | X | T | B A | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00 |
| metadynamics | same_plane | Y | T | A B | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00 |
| metadynamics | same_plane | Y | T | B A | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00 |
| metadynamics | same_plane | Z | T | A B | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00 |
| metadynamics | same_plane | Z | T | B A | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00 |
| constraint | atoms | X | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | X | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | X | T | A B | **wrong**: largest deviation of the positions 6.0e+00, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | X | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | Y | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 |
| constraint | atoms | Y | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 |
| constraint | atoms | Y | T | A B | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 |
| constraint | atoms | Y | T | B A | **wrong**: largest deviation of the positions 1.7e+01, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 4.4e-16 |
| constraint | atoms | Z | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | Z | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | Z | T | A B | **wrong**: largest deviation of the positions 6.6e+00, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | Z | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 | right: largest deviation of the positions 0.0e+00, change of the variable 8.9e-16 |
| constraint | atoms | XY | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 |
| constraint | atoms | XY | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 |
| constraint | atoms | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | XZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 |
| constraint | atoms | XZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 |
| constraint | atoms | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | YZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 |
| constraint | atoms | YZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 |
| constraint | atoms | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | XYZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 |
| constraint | atoms | XYZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 |
| constraint | atoms | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | atoms | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | X | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | X | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | X | T | A B | **wrong**: largest deviation of the positions 6.0e+00, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | X | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | Y | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | across | Y | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | across | Y | T | A B | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | across | Y | T | B A | **wrong**: largest deviation of the positions 1.7e+01, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | across | Z | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | Z | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | Z | T | A B | **wrong**: largest deviation of the positions 6.6e+00, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | Z | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | across | XY | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 |
| constraint | across | XY | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 |
| constraint | across | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | XZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 |
| constraint | across | XZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 |
| constraint | across | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | YZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 |
| constraint | across | YZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 |
| constraint | across | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | XYZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 |
| constraint | across | XYZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 |
| constraint | across | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | across | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | X | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | X | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | X | T | A B | **wrong**: largest deviation of the positions 6.0e+00, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | X | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | Y | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | Y | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | Y | T | A B | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | Y | T | B A | **wrong**: largest deviation of the positions 3.3e+01, change of the variable 1.1e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 1.8e-15 |
| constraint | triclinic | Z | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | triclinic | Z | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | triclinic | Z | T | A B | **wrong**: largest deviation of the positions 4.7e+01, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | triclinic | Z | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 | right: largest deviation of the positions 0.0e+00, change of the variable 3.6e-15 |
| constraint | triclinic | XY | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 |
| constraint | triclinic | XY | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.4e-10 |
| constraint | triclinic | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | XZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 |
| constraint | triclinic | XZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.1e-10 |
| constraint | triclinic | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | YZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 |
| constraint | triclinic | YZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 5.2e-10 |
| constraint | triclinic | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | XYZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 |
| constraint | triclinic | XYZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.1e-10 |
| constraint | triclinic | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | triclinic | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | X | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | X | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | X | T | A B | **wrong**: largest deviation of the positions 1.1e+01, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | X | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | Y | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 |
| constraint | centres | Y | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 |
| constraint | centres | Y | T | A B | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 |
| constraint | centres | Y | T | B A | **wrong**: largest deviation of the positions 1.1e+01, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 6.7e-11 |
| constraint | centres | Z | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | Z | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | Z | T | A B | **wrong**: largest deviation of the positions 1.1e+01, change of the variable 1.2e+01 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | Z | T | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 | right: largest deviation of the positions 0.0e+00, change of the variable 3.3e-11 |
| constraint | centres | XY | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 1.3e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 1.3e-10 |
| constraint | centres | XY | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 1.3e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 1.3e-10 |
| constraint | centres | XY | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | XY | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | XZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 2.9e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 2.9e-10 |
| constraint | centres | XZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 2.9e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 2.9e-10 |
| constraint | centres | XZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | XZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | YZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 4.3e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.3e-10 |
| constraint | centres | YZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 4.3e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 4.3e-10 |
| constraint | centres | YZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | YZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | XYZ | F | A B | right: largest deviation of the positions 0.0e+00, change of the variable 3.8e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 3.8e-10 |
| constraint | centres | XYZ | F | B A | right: largest deviation of the positions 0.0e+00, change of the variable 3.8e-10 | right: largest deviation of the positions 0.0e+00, change of the variable 3.8e-10 |
| constraint | centres | XYZ | T | A B | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | centres | XYZ | T | B A | **wrong**: runs, the variable is never computed | right: stops: SIGN needs a single axis |
| constraint | same_plane | X | T | A B | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00, change of the variable 0.0e+00 |
| constraint | same_plane | X | T | B A | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00, change of the variable 0.0e+00 |
| constraint | same_plane | Y | T | A B | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00, change of the variable 0.0e+00 |
| constraint | same_plane | Y | T | B A | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00, change of the variable 0.0e+00 |
| constraint | same_plane | Z | T | A B | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00, change of the variable 0.0e+00 |
| constraint | same_plane | Z | T | B A | **wrong**: stops after 0 steps | right: largest deviation of the positions 0.0e+00, change of the variable 0.0e+00 |
