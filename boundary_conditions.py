import numpy as np
import porepy as pp


class FlowBCs:
    @property
    def inflow_temperature(self):
        return self.units.convert_units(300, "K")

    @property
    def inflow_pressure(self):
        val = self.reference_variable_values.pressure
        val += self.units.convert_units(self.params.get("inflow_pressure"), "Pa")
        return val

    def in_faces(self, bg: pp.BoundaryGrid) -> np.ndarray:
        """Faces with inflow boundary conditions."""

        return self.domain_boundary_sides(bg).west

    def out_faces(self, bg: pp.BoundaryGrid) -> np.ndarray:
        """Faces with inflow boundary conditions."""
        return self.domain_boundary_sides(bg).east

    def dir_faces(self, sd):
        """Faces with Dirichlet boundary conditions."""
        return self.domain_boundary_sides(sd).west + self.domain_boundary_sides(sd).east

    def bc_type_darcy_flux(self, sd: pp.Grid) -> pp.BoundaryCondition:
        """Boundary condition type for Darcy flux.

        Dirichlet boundary conditions are defined on the north and south boundaries.

        Parameters:
            sd: Subdomain for which to define boundary conditions.

        Returns:
            bc: Boundary condition object.

        """
        # Define boundary condition on faces
        return pp.BoundaryCondition(sd, self.dir_faces(sd), "dir")

    def bc_values_pressure(self, bg: pp.BoundaryGrid) -> np.ndarray:
        """Boundary condition values for Darcy flux.

        Dirichlet boundary conditions are defined on the north and south boundaries,
        with a constant value of 0 unless fluid's reference pressure is changed.

        Parameters:
            subdomains: List of subdomains for which to define boundary conditions.

        Returns:
            bc: Boundary condition object.

        """
        vals = np.ones(bg.num_cells) * self.reference_variable_values.pressure
        vals[self.in_faces(bg)] = self.inflow_pressure
        return vals

    def bc_type_fluid_flux(self, sd: pp.Grid) -> pp.BoundaryCondition:
        """Boundary conditions on all external boundaries.

        Parameters:
            sd: Subdomain grid on which to define boundary conditions.

        Returns:
            Boundary condition object. Per default Dirichlet-type BC are assigned.

        """
        # Define boundary condition on all boundary faces.
        return pp.BoundaryCondition(sd, self.dir_faces(sd), "dir")

    def bc_type_enthalpy_flux(self, sd: pp.Grid) -> pp.BoundaryCondition:
        """Boundary condition type for the enthalpy.

        Dirichlet boundary conditions are defined on the north and south boundaries.

        Parameters:
            sd: Subdomain for which to define boundary conditions.

        Returns:
            bc: Boundary condition object.

        """
        # Define boundary condition on faces
        return pp.BoundaryCondition(sd, self.dir_faces(sd), "dir")

    def bc_values_temperature(self, bg: pp.BoundaryGrid) -> np.ndarray:
        """Boundary condition values for the FLUID Fourier heat flux."""
        # Get density and viscosity values on boundary faces applying trace to
        # interior values.
        # Append to list of boundary values
        vals = np.ones(bg.num_cells) * self.reference_variable_values.temperature
        vals[self.in_faces(bg)] = self.inflow_temperature
        return vals

    def bc_type_solid_fourier_flux(self, sd: pp.Grid) -> pp.BoundaryCondition:
        """Boundary condition type for the Fourier heat flux.

        Dirichlet boundary conditions are defined on the north and south boundaries.

        Parameters:
            sd: Subdomain for which to define boundary conditions.

        Returns:
            bc: Boundary condition object.

        """
        # Define boundary condition on faces
        return pp.BoundaryCondition(sd, self.dir_faces_temperature(sd), "dir")

    def bc_type_fourier_flux(self, sd: pp.Grid) -> pp.BoundaryCondition:
        """Boundary condition type for the Fourier heat flux.

        Dirichlet boundary conditions are defined on the north and south boundaries.

        Parameters:
            sd: Subdomain for which to define boundary conditions.

        Returns:
            bc: Boundary condition object.

        """
        # Define boundary condition on faces
        return pp.BoundaryCondition(sd, self.dir_faces_temperature(sd), "dir")

    def bc_values_solid_temperature(self, bg: pp.BoundaryGrid) -> np.ndarray:
        """Boundary condition values for the Fourier heat flux."""
        # Get density and viscosity values on boundary faces applying trace to
        # interior values.
        # Append to list of boundary values
        vals = np.ones(bg.num_cells) * self.reference_variable_values.temperature
        vals[self.in_faces(bg)] = self.inflow_temperature
        return vals


class FlowBCsSetup2:
    def dir_faces_temperature(self, sd):
        """Faces with Dirichlet boundary conditions."""
        ds = self.domain_boundary_sides(sd)
        return ds.west + ds.top + ds.bottom


class FlowBCsSetup3:
    def dir_faces_temperature(self, sd):
        """Faces with Dirichlet boundary conditions."""
        ds = self.domain_boundary_sides(sd)
        return ds.west
