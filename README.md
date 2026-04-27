# Local Thermal Non-Equilibrium Convection

This repository contains the run scripts for the REV-scale simulations in the manuscript
"Local Thermal Non-Equilibrium model concepts for convective porous medium flow — comparison and convergence study"
by Ivar Stefansson et al.

The code relies on the [PorePy](https://github.com/pmgbergen/porepy/) library. The results were produced on the `develop` branch of PorePy, commit hash `a02c992467d48ed8331433810039be7e8111fcb6`.

## Reproducing the results

The recommended way to reproduce the results is using Docker. Build the image using:
```bash
docker build -t ltne_convection .
```

Then run the container:
```bash
docker run --rm -it -v $(pwd)/results:/workdir/Local-Thermal-Non-Equilibrium-Convection/results ltne_convection
```

Inside the container, run the two setup scripts:
```bash
python run_setup_I.py
python run_setup_II.py
```

Results are saved to the `results/` folder as CSV files containing temperatures at different spatial locations and time steps.

## Code structure

- `run_setup_I.py`: Runs Setup I — a stationary convection problem. Performs spatial convergence in the x-direction and in the yz-directions independently. Four models are compared: Nakayama, Nuske, HomogenizationLTNE, and HomogenizationLTE.
- `run_setup_II.py`: Runs Setup II — a transient convection problem. Performs spatial and temporal convergence studies. The same four models are compared.
- `test_case_definitions.py`: Shared model runner, sub-case definitions, and model class registry for the two run scripts.
- `energy_balances.py`: Model extensions relative to the PorePy library to compute energy balances for the Local Thermal Non-Equilibrium (LTNE) models, including thermal conductivity parametrizations according to Nakayama et al. and Nuske et al.
- `model_setup.py`: Assembles the full model classes (LTNE and LTE) by combining mixins for geometry, boundary conditions, energy balance, and data saving.
- `boundary_conditions.py`: Boundary condition mixins for flow and temperature for the two setups.
- `geometry.py`: Defines the rectangular cuboid domain geometry and meshing for the 3D REV-scale simulations.
- `materials.py`: Material dataclasses for fluid and solid parameters.
- `common_params.py`: Shared physical parameters, material constants, and convergence sequences for cell counts and time steps.
- `visualization.py`: Data-saving mixins that record averaged temperatures along the flow direction at each time step.

## Related repository

The sister repository for the conduction comparison study (same model framework, without convection) is available at:
https://github.com/IvarStefansson/local_thermal_non-equilibrium
