from common_params import cells
from boundary_conditions import FlowBCsSetup2

from porepy.applications.test_utils.models import add_mixin

from test_case_definitions import (
    run_model,
    model_dict,
    sub_cases,
)

if __name__ == "__main__":
    case_name = "Setup_I"

    for model_name, model_class in model_dict.items():
        model_dict[model_name] = add_mixin(FlowBCsSetup2, model_class)

    for sub_case_name, sub_case_info in sub_cases.items():
        for model_name, model_class in model_dict.items():
            for nc in cells:
                for ncyz in [4, 8, 16]:
                    if nc > cells[0] and ncyz > 8:
                        # Spatial convergence done separately for x and (y and z).
                        continue
                    name = case_name + sub_case_name + f"/cells_{nc}_cellsyz_{ncyz}/"
                    run_model(
                        sub_case_info=sub_case_info,
                        nc=nc,
                        dt=-1.0,  # No time dependence in this case.
                        model_name=model_name,
                        model_class=model_class,
                        case_name=name,
                        num_cells_yz=ncyz,
                    )
