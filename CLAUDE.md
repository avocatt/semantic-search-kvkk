# KVKK semantic search

Early-stage project for semantic search over the Turkish data protection law. So far only `src/data_pipeline/downloader.py` exists; it fetches the law document from the official legislation site into `data/raw/`.

## Things the code does not show

- `data/` is gitignored on purpose (large source documents); only `.gitkeep` files are tracked.
- Running the downloader makes a live request to a government site; run it once, not in a loop.
- There are no tests yet. To check a change without running it: `python3 -m py_compile src/data_pipeline/downloader.py`.
