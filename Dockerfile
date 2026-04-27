# This file can be used to create a Docker image to reproduce results from:
#
#   "Local Thermal Non-Equilibrium Convection" — Ivar Stefansson et al.
#
# The runscripts are available at:
#   https://github.com/IvarStefansson/Local-Thermal-Non-Equilibrium-Convection
#
# The runscripts are an application of PorePy. The image is based on the PorePy
# development image, pinned to the exact commit used to produce the paper results.

# Start from the PorePy development base image.
FROM porepy/dev:latest

# Pin PorePy to the exact commit used for the paper results.
WORKDIR /workdir/porepy
RUN git fetch
RUN git checkout a02c992467d48ed8331433810039be7e8111fcb6

# Install the LTNE runscripts at the tagged release.
WORKDIR /workdir/
RUN git clone https://github.com/IvarStefansson/Local-Thermal-Non-Equilibrium-Convection
WORKDIR /workdir/Local-Thermal-Non-Equilibrium-Convection
RUN git checkout v1.0.0

# Set an entrypoint to the directory with the runscripts.
ENTRYPOINT ["bash"]
