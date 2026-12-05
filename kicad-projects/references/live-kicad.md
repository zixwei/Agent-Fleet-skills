# Live connection to KiCad (IPC API)

`scripts/kicad_live_mcp.py` is a small MCP server (stdio, JSON-RPC, no dependencies besides kicad-python) that reads and edits the board open in a running KiCad PCB editor. The plugin registers it in `.mcp.json` as `kicad-live`.

Sources: KiCad developer documentation, "For Add-on Developers" (IPC API) and "PCB Python Bindings" (dev-docs.kicad.org, checked 2026-10-13); kicad-python 0.8.0 on PyPI (released 2026-08-30, MIT licence), whose API the server uses.

## 1. Setup

1. KiCad 10 (KiCad 9 works for most tools): open the board in the PCB editor (from the project manager or `pcbnew` alone).
2. Preferences > Plugins: switch on the API server. KiCad then creates its socket: `api.sock` in the user's temporary folder (`/tmp/kicad/api.sock` on Linux and macOS, the Flatpak cache folder for the Flathub build, `%TEMP%\kicad\api.sock` on Windows); when the name is taken, KiCad adds its process ID.
3. Install the bindings for the Python that runs the server (the `python3` on the PATH of the app that starts MCP servers): `python3 -m pip install "kicad-python>=0.8"`. Some methods need KiCad 10.0.1 or newer (net queries) or 10.0 (groups).
4. Check by hand: `python3 skills/kicad-projects/scripts/kicad_live_mcp.py --check` prints the KiCad version and the open board, or what is missing.
5. A socket elsewhere (a second KiCad, a container, a renamed socket): set `KICAD_API_SOCKET=/path/to/api.sock` (or `ipc:///path/to/api.sock`) in the server's environment.

The server must run on the same computer as KiCad (the socket is local). Where the app runs MCP servers in a separate VM or in the cloud, the live tools cannot reach KiCad: use the file-based commands (`kicad_project.py`) instead, or add the server to a desktop client's own MCP configuration:

```json
{"mcpServers": {"kicad-live": {"command": "python3",
  "args": ["/full/path/to/boulder-hardware/skills/kicad-projects/scripts/kicad_live_mcp.py"]}}}
```

On Windows use `py` (or the full path of `python.exe`) as the command.

## 2. Tools

| Tool | Kind | What it does |
|---|---|---|
| `kicad_status` | read | KiCad and API versions, socket, open board, counts; says what is missing |
| `board_summary` | read | outline box, copper layers, footprints per side, nets, tracks and length per layer, vias, zones, selection size |
| `list_footprints` | read | reference, value, library footprint, x / y (mm), rotation, side, locked, DNP; regex filter, side filter |
| `footprint_info` | read | one footprint with every pad, its net and position |
| `list_nets`, `net_info` | read | net names; pads on a net, track segments and length per layer, vias |
| `get_selection` | read | what the user selected in the editor |
| `select` | editor | selects (highlights) footprints for the user |
| `move_footprints` | edit | absolute or relative moves, rotation, side flip; one undo step; locked parts refused unless `include_locked` |
| `refill_zones` | edit | refills all zones |
| `save_board` | edit | saves the open board |
| `run_drc` | read | kicad-cli DRC of the file on disk (`save_first` to include the open edits), counts and examples |

Coordinates are KiCad board coordinates in mm (origin top left of the page, y down), angles in degrees counter-clockwise as KiCad shows them. Edits change the open board only; the file changes when the board is saved, and Edit > Undo in KiCad reverts each tool call.

## 3. Limits of KiCad 9 and 10

- The API is served only by the running GUI, and only for the PCB editor: the schematic cannot be read or changed live (use `kicad_project.py` on the files, with KiCad closed for edits).
- There is no plotting, export or DRC in the API: `run_drc` and all outputs go through kicad-cli on the saved file.
- When a modal dialog is open in KiCad, calls answer "KiCad is not ready to reply": ask the user to close the dialog.
- Moves do not run the router: tracks attached to a moved footprint stay where they were (KiCad shows the ratsnest); tell the user to re-route or drag with the router in KiCad.

## 4. KiCad 11 plan

KiCad's documentation marks the SWIG `pcbnew` Python bindings deprecated since KiCad 9.0, with removal planned for KiCad 11.0, and the IPC API as their replacement; KiCad 11 is planned to add headless use through kicad-cli, plotting and export, and schematic editor support to the API.

This plugin's generator (`kicad-generator/generator/`) uses the SWIG bindings inside the KiCad 10 Python: `gen_pcb.py`, `check_pcb.py`, `check_sch.py`, `make_cpl.py`, `make_guide.py`, `silk.py`, `drc.py`, `route.py`, `finish_routes.py`, `kicad10.py`, `doctor.py`, and `kicad-library/scripts/lib_check.py`. The move, when KiCad 11 is released:

1. Keep KiCad 10 builds working as they are (the SWIG path stays for KiCad 10 projects).
2. Put the board operations behind one adapter (`kicad10.py` already gathers most of them): load / save, footprints (place, rotate, flip, fields), tracks and vias, zones and refill, net classes, DRC. Write a second implementation with kicad-python against KiCad 11's headless API server.
3. Port in order of risk: read-only checks (`check_pcb.py`, `make_cpl.py`, `make_guide.py`), then placement (`gen_pcb.py`, `silk.py`), then routing helpers (`route.py`, `finish_routes.py`).
4. Run both paths on every template and compare the boards with `kicad_project.py diff` until they match.
5. Add schematic tools to `kicad_live_mcp.py` when the API serves the schematic editor.

Until then, check `kicad_status` → `kicad_major` and the KiCad release notes before relying on a new API call.
