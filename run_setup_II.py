from common_params import cells, dts
from boundary_conditions import FlowBCsSetup3

from porepy.applications.test_utils.models import add_mixin

from test_case_definitions import (
    run_model,
    model_dict,
    sub_cases,
)

if __name__ == "__main__":
    case_name = "Setup_II"

    for key, model_class in model_dict.items():
        model_dict[key] = add_mixin(FlowBCsSetup3, model_class)

    for sub_case_name, sub_case_info in sub_cases.items():
        for model_name, model_class in model_dict.items():
            for nc in cells:
                for dt in dts:
                    if nc > cells[0] and dt < dts[0]:
                        # Spatial and temporal convergence done separately.
                        continue
                    if sub_case_name == "b":
                        dt = dt * 10
                    name = case_name + sub_case_name + f"/cells_{nc}_dt_{dt:.1e}/"
                    run_model(
                        sub_case_info=sub_case_info,
                        nc=nc,
                        dt=dt,
                        model_name=model_name,
                        model_class=model_class,
                        case_name=name,
                        num_cells_yz=4,
                    )
