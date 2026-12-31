# LDOS of large cells at k-points other than Γ in CP2K

Inputs, outputs and scripts for a CP2K pull request. For cells with an SCF at the Γ point only, CP2K calculates the density of states (DOS) and the local density of states (LDOS) on a k-point mesh. The LDOS integrated over the cell must equal the DOS.

![MoS₂](MoS2.png)

Monolayer MoS₂, periodic in x and y, 8×8 cell, 2×2 k-point mesh (automatic), PBE, TZVP-MOLOPT-PBE-GTH basis sets, GTH-PBE pseudopotentials. The structure is the ideal monolayer and was not relaxed. The basis sets have no diffuse functions: the calculations test DOS against LDOS and are no converged band structure.

- `MoS2`: the figure (energy step 0.1 eV). `before` ran with 4 MPI processes and `pr` with 2, so their run times cannot be compared; all other pairs ran with 2 processes each.
- `MoS2_not_moved`, `MoS2_moved`: energy step 0.5 eV. In `MoS2_moved` all atoms are moved by the same small vector (0.01 of the lattice vectors of the primitive cell). DOS and LDOS must not depend on this, but in the current CP2K master the integrated LDOS then equals the DOS: no atom is at exactly half a lattice vector any more. Such an atom could be put, depending on rounding errors, on opposite sides of the cell by the two searches for the nearest image, one for the matrices S(k) and H(k) and one for the LDOS.
- `H2_chain`: the regression test, four equal cells of a chain of H₂ molecules, with H atoms at half a lattice vector. The LDOS must be the same in each cell.
- `before`: the current CP2K master of 31 December 2026 (commit 078098e758). `pr`: with the pull request.
- In each folder: `input.inp`, `run.out.gz`, the DOS, and the LDOS files (`LDOS.tar.gz`). `ratio.py` integrates the LDOS and divides by the DOS (it reads unpacked files), `ratios.txt` is its output. `plot.py` draws the figure from `MoS2/*.txt`. `pull_request.diff`: the change.

The energies of DOS and LDOS files have different zeros; the curves are compared point by point on the same energy grid. The runs start from converged wavefunctions, which are not included; set `SCF_GUESS ATOMIC` to start without them. User names, computer names and folder names were removed from the outputs.
