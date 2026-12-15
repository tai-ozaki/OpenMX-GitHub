# OpenMX

[OpenMX website](https://www.openmx-square.org/) · [Downloads and patches](https://www.openmx-square.org/download.html) · [4.0 manual](https://www.openmx-square.org/openmx_man4.0/) · [User forum](https://www.openmx-square.org/forum/patio.cgi)

<a href="https://www.openmx-square.org/"><img align="right" width="128" src="https://www.openmx-square.org/OpenMX_LOGO_S.PNG" alt="OpenMX"></a>

**OpenMX** (Open source package for Material eXplorer) is a density functional theory package for electronic structure calculations. It uses norm-conserving pseudopotentials and localized pseudoatomic orbitals. It supports MPI and hybrid MPI/OpenMP calculations for molecules, surfaces, interfaces and bulk materials.

## Choose a version

| Version | Source | Notes |
| --- | --- | --- |
| 4.0 with patch 4.0.1 | [Source](openmx4.0/source/) · [Examples](openmx4.0/work/) | CPU distribution with the [May 8, 2026 patch](https://www.openmx-square.org/bugfixed/26May08/README.txt) applied. The startup banner still reads 4.0. |
| 3.9.5 | [Historical source](openmx3.9/source3.9/) | See the [3.9 manual](https://www.openmx-square.org/openmx_man3.9/). |
| 3.9.2 | [Historical development snapshot](openmx3.9/source3.9-dev/) | Version recorded in `openmx_common.h`. |

## Run the methane example

Start in the repository root. With Python 3, restore the [2019 basis functions and pseudopotentials](https://www.openmx-square.org/vps_pao2019/) from the official archive.

```sh
python3 tools/restore_openmx4.py
```

Configure `CC`, `FC` and `LIB` in the [makefile](openmx4.0/source/makefile) for your MPI and math libraries. The supplied settings use Intel oneAPI. See the [installation guide](https://www.openmx-square.org/openmx_man4.0/s4_1_required-libraries.html) or the [GNU compiler example](docs/openmx4.md#build-with-gnu-and-open-mpi).

```sh
make -C openmx4.0/source install
cd openmx4.0/work
mpirun -np 1 ./openmx Methane.dat -nt 1 > met.std
```

Check `met.std` for normal termination and `met.out` for the total energy. For this input, expect approximately **−8.033541 Hartree**. See the [test calculation](https://www.openmx-square.org/openmx_man4.0/s5_test-calc.html) for an explanation of the output.

[Snapshot contents, offline setup and checksums](docs/openmx4.md) · [Reporting a numerical result or proposing a change](CONTRIBUTING.md)

## License

OpenMX is distributed under the [GNU General Public License, version 3](LICENSE). Development began in the Ozaki group in 2000.

## Contributors

T. Ozaki (Univ. of Tokyo),
H. Kino (NIMS),
J. Yu (SNU),
M.J. Han (KAIST),
M. Ohfuchi (Fujitsu Labs.),<br>
F. Ishii (Kanazawa Univ.),
K. Sawada (RIKEN),
Y. Kubota (Kanazawa Univ.),
Y.P. Mizuta (Osaka Univ.),<br>
H. Kotaka (Kyoto Univ.),
N. Yamaguchi (Kanazawa Univ.),
H. Sawahata (Kanazawa Univ.),<br>
T.B. Prayitno (Univ. Negeri Jakarta),
T. Ohwaki (Fujimi Incorporated),
T.V.T Duy (AISIN SEIKI),<br>
M. Miyata (JAIST),
G. Jiang (Wuhan Univ. of Sci. and Tech.),
T. Iitaka (RIKEN),<br>
P.-H. Chang (George Mason Univ.),
A. Terasawa (Tokyo Tech),
Y. Gohda (Tokyo Tech),<br>
H. Weng (CAS),
Y. Shiihara (Toyota Tech. Inst.),
M. Toyoda (Tokyo Tech),
Y. Okuno (FUJIFILM),<br>
R. Perez (UAM),
P.P. Bell (UAM),
M. Ellner (UAM),
Yang Xiao (NUAA),
A.M. Ito (NIFS),<br>
M. Otani (AIST),
M. Kawamura (Univ. of Tokyo),
K. Yoshimi (Univ. of Tokyo),
C.-C. Lee (Tangkam Univ.),<br>
Y.-T. Lee (Academia Sinica),
M. Fukuda (Univ. of Tokyo),
S. Ryee (KAIST),
K. Terakura (AIST)
