# Additional replay
Decode addendum.b64 to addendum.tar.xz. SHA256 `db708506d1d6c0f046ceffffc4aa340e7726f97dfc85e8fcdfa1821f68ef9fd5`. Extract in directory of main replay and run `sha256sum -c ADDENDUM_SHA256SUMS`, then `OPENBLAS_NUM_THREADS=1 python -u finite_cycle.py` and `OPENBLAS_NUM_THREADS=1 python -u finite_energy.py`. Both passed; see ADDENDUM.md.
