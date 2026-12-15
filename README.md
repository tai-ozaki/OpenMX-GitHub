# OpenMX Ver. 4.0

[Website](https://www.openmx-square.org/) · [Downloads](https://www.openmx-square.org/download.html) · [English manual](https://www.openmx-square.org/openmx_man4.0/) · [日本語マニュアル](https://www.openmx-square.org/openmx_man4.0jp/index.html) · [Forum](https://www.openmx-square.org/forum/patio.cgi) · [Contributors](#contributors)

<a href="https://www.openmx-square.org/"><img align="right" width="128" src="https://www.openmx-square.org/OpenMX_LOGO_S.PNG" alt="OpenMX"></a>

**OpenMX** (Open source package for Material eXplorer) calculates the electronic, magnetic and structural properties of materials from first principles. It combines density functional theory (DFT) with norm-conserving pseudopotentials and optimized pseudo-atomic basis functions.

The same framework treats isolated molecules and clusters, solids, surfaces, interfaces, low-dimensional materials and liquids. OpenMX supports large-scale calculations with MPI and hybrid MPI/OpenMP parallelism. Applications include geometry optimization, molecular dynamics, charge transport through nanoscale junctions, and calculations of optical response and core-electron binding energies.

**[OpenMX 4.0 source](openmx4.0/source/)** · [Example inputs](openmx4.0/work/) · [Build instructions](docs/openmx4.md)

This repository contains the CPU version with [patch 4.0.1](https://www.openmx-square.org/bugfixed/26May08/README.txt) applied. The program still displays `4.0` at startup.

## What's new in Ver. 4.0

| Research task | New capabilities |
| --- | --- |
| Analyze electronic states and chemical bonds | Construct [closest Wannier functions](https://www.openmx-square.org/openmx_man4.0/s47_1_cwf.html) and resolve bonding and antibonding contributions with [COHP and COOP](https://www.openmx-square.org/openmx_man4.0/s24_cohp-coop.html). |
| Study surfaces | Map the [regional chemical potential](https://www.openmx-square.org/openmx_man4.0/s52_rcp.html) to analyze surface electronic states. |
| Simulate structural changes | Run NPT molecular dynamics with the [Parrinello–Rahman](https://www.openmx-square.org/openmx_man4.0/s20_6_npt-vs-pr.html) or [Wentzcovitch](https://www.openmx-square.org/openmx_man4.0/s20_7_npt-vs-wv.html) method and optimize unit cells under constraints with RFC5. |
| Connect OpenMX to other tools | Generate inputs from CIF files with [cif2omx](https://www.openmx-square.org/openmx_man4.0/s8_3_gen-dat-files.html), calculate transport coefficients with [BoltzTraP or BoltzTraP2](https://www.openmx-square.org/openmx_man4.0/s63_boltztrap.html), and call OpenMX from external programs through the OpenMX API. |

[Overview of methods and features](https://www.openmx-square.org/openmx_man4.0/s2_about-openmx.html) · [Related papers](https://www.openmx-square.org/openmx_man4.0/s3_related-papers.html)

## Run the methane example

The [quick start](https://www.openmx-square.org/openmx_man4.0/s1_quick-start.html) walks through a first calculation. For this repository, start at the repository root and use Python 3 to restore the [2019 basis functions and pseudopotentials](https://www.openmx-square.org/vps_pao2019/) from the official archive.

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

## Contributors

The Ozaki group began developing OpenMX in 2000. The 43 contributors below are listed in the order and with the affiliations given on the cover of the [English Ver. 4.0 manual](https://www.openmx-square.org/openmx_man4.0/openmx4.0.pdf#page=1).

| Contributor | Affiliation |
| --- | --- |
| T. Ozaki | Univ. of Tokyo |
| H. Kino | ISM |
| J. Yu | SNU |
| M.J. Han | KAIST |
| M. Ohfuchi | JST-CRDS |
| F. Ishii | Kanazawa Univ. |
| K. Sawada | Kanazawa Univ. |
| Y. Kubota | Kanazawa Univ. |
| Y.P. Mizuta | Kanazawa Univ. |
| H. Kotaka | Matlantis Corp. |
| N. Yamaguchi | Kanazawa Univ. |
| H. Sawahata | Kanazawa Univ. |
| Yaotang Zhang | Kanazawa Univ. |
| S. Yanase | Kanazawa Univ. |
| T.B. Prayitno | Univ. Negeri Jakarta |
| T. Ohwaki | Fujimi Inc. |
| T.V.T Duy | AISIN SEIKI |
| M. Miyata | AIST |
| G. Jiang | Wuhan Univ. of Sci.&Tech. |
| P.-H. Chang | George Mason Univ. |
| H. Kawai | Niigata Univ. |
| Seokkyu An | Daiwa Securities |
| T. Iitaka | RIKEN |
| A. Terasawa | RIST |
| Y. Gohda | Tokyo Science Univ. |
| H. Weng | CAS |
| Y. Shiihara | Toyota Tech. Inst. |
| M. Toyoda | Shin-Etsu Chemical Co., Ltd. |
| Y. Okuno | FUJIFILM |
| R. Perez | UAM |
| P.P. Bell | UAM |
| M. Ellner | UAM |
| Yang Xiao | NUAA |
| A.M. Ito | NIFS |
| M. Otani | Univ. of Tsukuba |
| M. Kawamura | Yokohama National Univ. |
| K. Yoshimi | Univ. of Tokyo |
| C.-C. Lee | Tamkang Univ. |
| Y.-T. Lee | National Taitung Univ. |
| M. Fukuda | Univ. of Tokyo |
| Babu Baijnath Prasad | Univ. of Tokyo |
| S. Ryee | Univ. of Hamburg |
| K. Terakura | AIST |

## Earlier versions

The [3.9.5 source](openmx3.9/source3.9/) and [3.9.2 development snapshot](openmx3.9/source3.9-dev/) remain available with the [Ver. 3.9 manual](https://www.openmx-square.org/openmx_man3.9/).

## License

OpenMX is distributed under the [GNU General Public License, version 3](LICENSE).
