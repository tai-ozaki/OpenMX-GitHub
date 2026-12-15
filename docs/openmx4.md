# OpenMX 4.0 CPU distribution

The first 4.0 snapshot contains the April 26, 2026 source and examples. The next commit applies the May 8, 2026 patch by replacing exactly three files.

- [source/Band_DFT_Dosout.c](../openmx4.0/source/Band_DFT_Dosout.c)
- [source/Mulliken_Charge.c](../openmx4.0/source/Mulliken_Charge.c)
- [work/GaAs.dat](../openmx4.0/work/GaAs.dat)

The [official patch instructions](https://www.openmx-square.org/bugfixed/26May08/README.txt) place `GaAs.dat` in `work/`. The version string in [openmx_common.h](../openmx4.0/source/openmx_common.h) remains `4.0`. Include the Git commit ID when reporting a calculation.

## Verify the distribution

The [OpenMX download page](https://www.openmx-square.org/download.html) links both archives. The SHA-256 values below were computed from the downloaded files.

| Archive | SHA-256 |
| --- | --- |
| [openmx4.0.tar.gz](https://www.openmx-square.org/openmx4.0.tar.gz) | `8d5338faf70885f276352bbd2826cdfed2ffd08f33eca58752666d79a7d0c3bf` |
| [patch4.0.1.tar.gz](https://www.openmx-square.org/bugfixed/26May08/patch4.0.1.tar.gz) | `c5312eeee13e17e0123beeb4eb2379bcf7c7cafa1815b1dcf6846452f9620bef` |

Git tracks 488 files in `source/` and 524 in `work/`, including 510 text inputs with the `.dat` extension. The patch is already applied in the 4.0.1 snapshot.

## Restore additional files

Run these commands from the repository root. Choose one of the following options.

| Purpose | Command |
| --- | --- |
| Download the official 4.0 archive and install the database | `python3 tools/restore_openmx4.py` |
| Use an existing archive offline | `python3 tools/restore_openmx4.py --archive /path/to/openmx4.0.tar.gz` |
| Restore all omitted files from the archive | `python3 tools/restore_openmx4.py --all --archive /path/to/openmx4.0.tar.gz` |

The script verifies the archive hash before extracting anything. It skips existing files. Use a fresh checkout to reproduce the distribution exactly. The default restores the 566 files under `DFT_DATA19/`. The online download is about 182 MiB.

The `--all` option adds 207 files, including test results, helper scripts, reference outputs (`.out`, `.std`, `.df_re` and `.df_im`), two prebuilt API libraries and `work/geoopt_example/B2C62_BFGS.dat`. That particular file contains a tar archive despite its extension. The API libraries come from the unpatched distribution. Rebuild them locally for use with patched code.

## Build with GNU and Open MPI

The following example uses GCC and GFortran 14, Open MPI 5, ScaLAPACK linked against Open MPI, BLAS, LAPACK and FFTW 3. Install the corresponding development headers and libraries first. If they are outside the default search paths, adjust the include and library paths for your system.

From the repository root, after restoring the database, run the following in a fresh checkout.

```sh
make -C openmx4.0/source install \
  CC='mpicc -O1 -fopenmp -fcommon -fgnu89-inline -Wno-implicit-function-declaration -I./elpa-2018.05.001' \
  FC='mpifort -O1 -fopenmp -fallow-argument-mismatch -I./elpa-2018.05.001' \
  LIB='-lscalapack-openmpi -llapack -lblas -lfftw3 -lmpi_usempif08 -lmpi_usempi_ignore_tkr -lmpi_mpifh -lgfortran -lpthread -lm -ldl'
cd openmx4.0/work
mpirun -np 1 ./openmx Methane.dat -nt 1 > met.std
grep -E 'Utot  =|normally finished' met.std
```

For the patched source on Debian 13 with one MPI process and one OpenMP thread, `work/Methane.dat` converged in 13 SCF iterations with a total energy of −8.033540953061 Hartree. Last digits and iteration counts may vary across builds. The separate file `work/input_example/Methane.dat` uses different settings. Compare it only with its own reference output, available with `--all`.
