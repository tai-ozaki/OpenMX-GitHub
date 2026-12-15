# Contributing to OpenMX

## Report a calculation

Start with the smallest input that reproduces the behavior. Include enough information for another researcher to run it independently.

- OpenMX version, patch level and Git commit (`git rev-parse HEAD`).
- Input file and database version, including any modified PAO or VPS files.
- Compiler versions, build flags, MPI implementation and numerical libraries.
- Run command, number of MPI processes and OpenMP threads per process.
- Expected and observed results with units. For convergence problems, include the SCF history and stopping criterion.

Remove private paths and unpublished data before sharing. For usage questions, see the [OpenMX Forum](https://www.openmx-square.org/forum/patio.cgi).

## Propose a change

1. Start a branch from the revision you want to improve. Keep each change focused on one problem.
2. Run the same input before and after the change. Report the observable, units, numerical difference and an appropriate tolerance. For performance changes, include the hardware and elapsed time for both runs.
3. Check the diff for unrelated formatting changes, generated files and machine-specific paths. Include a small regression case where practical.
4. Open a pull request describing the problem, the change and your checks. Identify any cases you could not test.

For changes to a physical method, cite the relevant equations or paper and explain the conventions used in the code.
