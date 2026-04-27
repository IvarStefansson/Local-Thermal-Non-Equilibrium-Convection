import copy
import os

import numpy as np
import porepy as pp

from common_params import (
    base_path,
    fluid_vals_3d,
    params_3d,
    granite_vals,
)
from energy_balances import (
    LTDFluid,
    LTDSolid,
    ThermalParametersNuske,
    ThermalParametersNakayama,
    AdditonalTermNakayama,
)
from model_setup import LTNE_Base, LTE_Base


def run_model(
    sub_case_info: dict,
    nc: int,
    dt: float,
    model_name: str,
    model_class: type,
    case_name: str,
    stationary: bool = True,
    num_cells_yz: int = 4,
):
    """Run the model for a given number of cells and time step."""
    if not os.path.exists(base_path + case_name):
        os.makedirs(base_path + case_name, exist_ok=True)

    print(f"Running {case_name + model_name}...")
    params_loc = copy.deepcopy(params_3d)
    solid_vals = granite_vals.copy()
    solid_updates = sub_case_info["solid_updates"]
    solid_vals.update(solid_updates)
    if case_name.startswith("Setup_II"):
        t_end = sub_case_info["t_end"]
        num_save = 11
    else:
        t_end = 1e6
        dt = t_end
        params_loc["stationary"] = stationary
        num_save = 2
    params_loc.update(
        {
            "material_constants": {
                "solid": LTDSolid(**solid_vals),
                "fluid": LTDFluid(**fluid_vals_3d),
            },
            "file_name": model_name,
            "folder_name": f"results/{case_name}",
            "num_cells_x": nc,
            "num_cells_yz": num_cells_yz,
            "time_manager": pp.TimeManager([0, t_end], dt, constant_dt=True),
            "times_to_export": np.linspace(0, t_end, num_save),
            "inflow_pressure": sub_case_info["dp"],
            "reference_variable_values": pp.ReferenceVariableValues(
                pressure=1e5, temperature=350
            ),
        }
    )
    model = model_class(params_loc)

    pp.run_time_dependent_model(model, params_loc)
    # Save the results.
    model.exporter.write_pvd()
    if model_name == "HomogenizationLTE":
        pth = base_path + f"{case_name + model_name}.csv"
        vals = model.results["temperature"]
        np.savetxt(pth, vals, delimiter=",", header="Time,X-coordinate,Temperature")
    else:
        for phase, phase_name in zip(["solid", "fluid"], ["solid", "void"]):
            pth = base_path + f"{case_name + phase_name}_{model_name}.csv"
            vals = model.results[phase + "_temperature"]
            np.savetxt(
                pth,
                vals,
                delimiter=",",
                header="Time,X-coordinate,Temperature",
            )
    return model.results


sub_cases = {
    "c": {
        "t_end": 0.02,
        "dp": 1e3,
        "solid_updates": {
            "thermal_conductivity": 205,
            "effective_thermal_conductivity_porous_medium": 176.787,
        },
    },
}


class Nuske(ThermalParametersNuske, LTNE_Base):
    pass


class Nakayama(ThermalParametersNakayama, AdditonalTermNakayama, LTNE_Base):
    pass


model_dict = {
    "Nakayama": Nakayama,
    "Nuske": Nuske,
    "HomogenizationLTNE": LTNE_Base,  # Homogenization is default for both LTNE
    "HomogenizationLTE": LTE_Base,  # and LTE models
}
