#!/bin/bash
# Re-apply the 23 Dec 2026 Genij Ortopedii additions after any rebuild (all steps idempotent).
cd "$(dirname "$0")"
python3 go_apply.py && python3 insert_figs.py && python3 lof_patch.py
grep -l 'id="go-kurgan"' ../../chapters/*/index.html | wc -l   # expect 58
grep -l 'id="go-fig"'    ../../chapters/*/index.html | wc -l   # expect 10
