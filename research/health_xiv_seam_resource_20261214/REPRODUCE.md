# Reproduce HEALTH XIV SOURCE_ONLY

No assembler, emulator or new ROM generation is necessary or authorized by this package. The reference is frozen DYAD11, source 8788708635d089b954fc10a632d657e521a7d700, ROM SHA256 9b28cbf5350d80948ce817fb53af6f8fa722fafe77fe1de0527e962133c556ea. Fetch the exact existing archive from EVIDENCE_INDEX.json at https://github.com/Odourman/mellanrum/blob/858d694cd1c0592ab21305d817ea0857b32e9bf1/experiments/health_xiii_dyad11_20261214/EVIDENCE_INDEX.json . Combine four numbered Drive parts. SHA256 8c66136c9f9aff337fb5029959320c7916bd55785b18e9d75fae3b7479374705. Preserve original bytes. `sha256sum -c MANIFEST.sha256` in this report archive and independently in the reference archive. Use Python 3, NumPy and Pillow. No source modification, no ROM write; copy pre-existing listing/symbol/bin into read-only analysis input directory. Scripts write analysis outputs only.

```
# E: extracted existing reference archive, Z: original reference zip, O: new analysis output
E=/path/to/extracted/DYAD11_evidence
Z=/path/to/MELLANRUM_DYAD11_EVIDENCE.zip
O=/path/to/new/source_only_analysis
mkdir -p "$O/snapshot"
cp "$E/DYAD11/r3.bin" "$E/DYAD11/r3.lst" "$E/DYAD11/r3.sym" "$O/snapshot/"
python audit_resources.py "$E" "$Z" "$O"
python geometry_audit.py "$E" "$O"
python borders_refined.py "$E" "$O"
python visible_bounds.py "$O/snapshot" > "$O/static_paths.log"
python register_windows.py "$O/snapshot" > "$O/register_windows.log"
python last_sprite_row_audit.py "$E/DYAD11" "$O/last_sprite_row_audit.json"
cmp "$O/snapshot/wcet.json" "$E/DYAD11/wcet.json"
cmp "$O/snapshot/visible_bounds.json" "$E/DYAD11/visible_bounds.json"
```

Compare JSON/CSV outputs with delivered values. Known corrected adapter: TopLMask $BF is audio scratch by capture, derive only agreed source-legal mask bits using reverse restore order. Any missing picture/dump/hash fails, not a pass. Occupancy results are conditional on palette and conservative occlusion exclusions, not full exact RGB. `register_windows.csv` is completion-cycle estimate from longest archived static path per endpoint, not bus trace. `create_delivery.py` aggregates and annotates original images; adapt three local path constants and font path to your filesystem, never create synthetic evidence. Historical trace JSON explicitly different hashes. A1 is unexecuted proposed layout JSON and pseudocode, not a generated ROM or assembled source. Future native gates only after separate authorization and approved fresh toolchain qualification. 
