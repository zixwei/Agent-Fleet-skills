# __MODEL__ — procedural Blender model

All geometry is Python code in `_bridge/lib/`; `__MODEL__.blend` is a build product and is never edited by hand.
Coordinates: metres, +X = left side, -Y = forward, +Z = up. Pair parts are modelled for the left side and mirrored.

## Layout

- `_bridge/lib/proj_paths.py` — paths; `proj_prims.py` — geometry primitives (numpy); `proj_blender.py` — bpy helpers,
  materials; `proj_parts.py` — parts catalog (`Part`, mirroring, custom properties, CSV); `proj_build.py` — build order.
- `_bridge/lib/proj_<subsystem>.py` — one module per subsystem (`COLLECTION`, `DEPENDS`, `parts()`).
- `_bridge/restore.py` — full rebuild into an empty scene + checks, publishes only if both pass.
- `_bridge/update_subsystem.py` — rebuild one subsystem inside the saved model, prove nothing else changed, check,
  publish with `PROJ_SAVE=1`.
- `_bridge/check_model.py`, `_bridge/check_lib.py` — checks; `_bridge/render_views.py` — control renders.
- `docs/` — sources, dimensions, assumptions (estimates marked **E**), status of findings.
- `Renders/` — published reports and control renders; `catalog/` — parts diagrams, generated `model_parts.csv`.

## Commands

```sh
blender -b --factory-startup --python-exit-code 1 --python _bridge/restore.py          # PROJ_NO_SAVE=1: test only
blender -b __MODEL__.blend --python-exit-code 1 --python _bridge/check_model.py
PROJ_SUBSYSTEM=proj_mech blender -b __MODEL__.blend --python-exit-code 1 --python _bridge/update_subsystem.py   # PROJ_SAVE=1 publishes
blender -b __MODEL__.blend --python-exit-code 1 --python _bridge/render_views.py       # PROJ_ENGINE=CYCLES
```

Commit code, the published `.blend`, `Renders/` and `docs/` together; `.blend` and images go through Git LFS.
