---
name: 3d-print
description: Design and change 3D-printable parts using the openscad and build123d MCP servers. Use for any request to make, modify, size or export a part meant for a 3D printer — brackets, spacers, enclosures, clips, jigs, replacement parts, STL/3MF output — and whenever a model must be proven printable before it is handed over.
---

# 3D printable parts

Two servers are connected. Pick by the part, not by habit, then run the same proof loop for both.

| Server | Use it for | Not for |
|---|---|---|
| `openscad` | Plates, spacers, brackets, boxes, anything you can read in 40 lines of CSG; primitives via `create_3d_model` | Fillets (it has no fillet operator), threads, shells that need face selection |
| `build123d` | Fillets and chamfers, enclosures, snap fits, screw bosses, threads, anything needing measurement or STEP | Throwaway shapes — slower start (OCCT) and more API surface to get wrong |

## The loop (both servers)

1. **Model through the server, never by writing files.**
   - OpenSCAD: `create_model_from_scad`; edits go `get_model_source` → `modify_3d_model` with `expected_revision`.
   - build123d: `execute` with build123d code; the session persists, so build one feature at a time.
2. **Look at it.** OpenSCAD: `get_model_preview` for `perspective`, `front`, `top`, `right`. build123d: `render_view` (first call is slow while VTK initialises — allow ~40 s, don't retry it).
3. **Prove it.**
   - build123d only: `validate` (validity gate — refuses non-manifold solids), `analyze_printability` (overhangs, thin walls, FDM findings), `measure`, `find_holes`.
   - Always, on the exported STL:

     ```bash
     python "<this skill's folder>/check_print.py" "<file.stl>" --nozzle 0.4 --bed 200 200
     ```

     `check_print.py` ships with this skill and needs `trimesh` and `numpy`. On this machine use
     `C:/Users/IsmarWolf/Projetos/openscad/openscad-tools/.venv/Scripts/python.exe`, which has both.
     Use forward slashes in bash: backslash paths lose their separators. Pass the user's real bed
     size to `--bed` when they name a printer.

     Ray-cast wall thickness, watertightness, non-manifold edges, footprint, volume. Verified exact
     against known 1/3/8 mm boxes; exit code 0 and no `FAIL` means printable.
4. **Fix and re-run** until clean. Two failed fixes: stop and report what is still wrong.
5. **Export.** OpenSCAD: `export_model` (`stl` or `3mf`). build123d: `export` with `stl` (slicer) and
   `step` (if the user will reopen it in CAD). Say the full path.

## Who prints it

The user models; someone else prints. Nothing here slices or drives a printer — there is no slicer to
install and no reason to guess print time. What the receiving printer needs is a file plus a spec, and
what the user needs is confidence the file is not going to bounce back.

- **Deliver STL and, where the geometry allows, STEP.** STL for direct slicing, STEP when the printer may
  need to repair, reorient or re-parametrise. build123d exports both; OpenSCAD cannot make STEP, so say so
  rather than implying one exists.
- **STL carries no units.** State "millimetres" every time; a print shop that assumes inches prints a
  paperweight.
- **Keep the part inside a 200 × 200 × 200 mm envelope** unless the user says which printer it goes to.
  Flag anything bigger and ask for the bed size.
- **Say which face goes down** and whether the part needs support, a brim or a raft. The person slicing it
  should not have to reverse-engineer the design intent.
- **PLA is the default assumption**: 210–220 °C nozzle, 55–65 °C bed, 3 perimeters, 15–20 % infill. State
  it as the recommendation, not as a command — they may print PETG or ASA.
- **PLA density 1.24 g/cm³** if a material estimate is useful; say it is pre-slice.

## Resolution and fillets

- `$fn` 32–64 for printed holes and bosses; save 96+ for surfaces that show. Big `$fn` everywhere makes
  huge STLs and slow slices.
- Design for the bed face: put the largest flat face down and say whether it needs rotating in the slicer.
- **No fake fillets in OpenSCAD.** `minkowski`/`hull` tricks explode triangle counts — if the part needs a
  fillet that matters (strength, snap fit, feel), use build123d's `fillet()` instead.

## Server quirks worth knowing

- **build123d export is sandboxed** to the server's working directory and `%TEMP%`. An absolute path into
  another folder is refused ("outside the allowed write roots"). Export with a relative name
  (`out/<part>`), then run `check_print.py` on the absolute path and copy the file where the user wants it.
- **Don't call build123d's `health_check`** on this machine: it times out after 150 s and restarts the
  worker, wiping the session. `render_view`, `validate`, `measure` and `export` all work.
- **build123d API drift is real.** On an `execute` failure, read `last_error`, check `version`, and fix the
  call rather than rewriting the whole model. Do not switch syntax between runs.
- `get_capabilities` on the OpenSCAD server lists the exact primitive parameter names — read it instead of
  guessing (`torus` is `major_radius`/`minor_radius`).

## Output discipline

- Never call a part printable off a PNG. Quote the number: `walls min 1.01 mm`, `0 findings`,
  `Validity gate: PASS`, or the `FAIL` text.
- Report the four numbers a person checks before slicing: size, volume, thinnest wall, hole sizes.
- End every finished part with a handoff block: file paths (STL, STEP if any), size in mm, volume, thinnest
  wall, overhang %, hole sizes with their clearances, which face goes down, support/brim need, material
  recommendation. That block is what the user forwards to whoever prints it.
- Restate user measurements back in millimetres before modelling; ask only when two of them conflict.
