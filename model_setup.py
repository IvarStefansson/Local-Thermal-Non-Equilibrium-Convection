import porepy as pp

from boundary_conditions import FlowBCs
from energy_balances import (
    FluidMassAndEnergyBalanceLTNE,
    NonzeroInitialConditionLTE,
    BatzleAndWangFluid,
)
from geometry import RectangularCuboid
from visualization import DataSaving, DataSaving3d, DataSavingLTE


class SingleDimModel(  # type: ignore
    FlowBCs,
    pp.constitutive_laws.CubicLawPermeability,
    DataSaving,
    FluidMassAndEnergyBalanceLTNE,
):
    pass


class LTNE_Base(  # type: ignore
    RectangularCuboid,
    FlowBCs,
    DataSaving3d,
    # BatzleAndWangFluid,
    FluidMassAndEnergyBalanceLTNE,
):
    pass


class LTEAdjustments(NonzeroInitialConditionLTE):
    def thermal_conductivity(self, subdomains: list[pp.Grid]) -> pp.ad.Operator:
        """Thermal conductivity [m^2].

        The thermal conductivity is computed as the porosity-weighted average of the
        fluid and solid thermal conductivities. In this implementation, both are
        considered constants, however, if the porosity changes with time, the weighting
        factor will also change.

        Parameters:
            subdomains: List of subdomains where the thermal conductivity is defined.

        Returns:
            Cell-wise conductivity operator.

        """
        nc = sum(sd.num_cells for sd in subdomains)
        conductivity = (
            pp.wrap_as_dense_ad_array(1, nc)
            * self.solid.effective_thermal_conductivity_porous_medium
        )
        return self.isotropic_second_order_tensor(subdomains, conductivity)


class LTE_Base(  # type: ignore
    RectangularCuboid,
    FlowBCs,
    DataSavingLTE,
    LTEAdjustments,
    pp.models.mass_and_energy_balance.MassAndEnergyBalance,
):
    """Model for the LTE test case."""
