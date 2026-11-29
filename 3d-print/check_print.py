"""Print-readiness check for an exported STL.

OpenSCAD cannot inspect its own output, so run this after a render
(needs `pip install trimesh numpy`):

    python check_print.py model.stl --nozzle 0.4 --bed 200 200

Reports watertightness, manifold edges, degenerate faces, volume, footprint and
minimum wall thickness against a nozzle width, and exits non-zero on a hard fail.
"""

import argparse
import sys

import numpy as np
import trimesh


def check(path, nozzle, min_wall, bed):
    mesh = trimesh.load(path, force="mesh")
    if not isinstance(mesh, trimesh.Trimesh) or len(mesh.faces) == 0:
        raise SystemExit(f"FAIL  {path}: no triangle mesh found")

    fails, warns, notes = [], [], []

    # Mesh integrity
    if not mesh.is_watertight:
        fails.append("mesh is not watertight: a slicer will not know which side is solid")
    if not mesh.is_winding_consistent:
        fails.append("face winding is inconsistent: normals point both ways")

    counts = np.bincount(mesh.edges_unique_inverse)
    open_edges = int((counts == 1).sum())
    non_manifold = int((counts > 2).sum())
    if open_edges:
        fails.append(f"{open_edges} boundary edges (holes in the surface)")
    if non_manifold:
        fails.append(f"{non_manifold} non-manifold edges (three or more faces share them)")

    areas = mesh.area_faces
    tiny = int((areas < 1e-8).sum())
    if tiny:
        warns.append(f"{tiny} degenerate triangles (zero area)")

    if mesh.volume <= 0:
        fails.append("volume is zero or negative: inside-out or empty geometry")

    # Walls: shoot a ray inward from each sampled face centre and take the first
    # exit. A max-sphere probe centred on the surface returns ~0 at tangent
    # fillets, so it is not usable here.
    centers = mesh.triangles_center
    normals = mesh.face_normals
    if len(centers) > 3000:
        keep = np.random.default_rng(0).choice(len(centers), 3000, replace=False)
        centers, normals = centers[keep], normals[keep]
    eps = 0.005
    origins = centers - normals * eps
    locations, index_ray, _ = mesh.ray.intersects_location(
        ray_origins=origins, ray_directions=-normals, multiple_hits=True
    )
    thick = np.full(len(origins), np.nan)
    if len(index_ray):
        dist = np.linalg.norm(locations - origins[index_ray], axis=1) + eps
        for r in np.unique(index_ray):
            d = dist[index_ray == r]
            d = d[d > 2 * eps]
            if len(d):
                thick[r] = d.min()
    thick = thick[np.isfinite(thick) & (thick > 0)]
    min_t = float(thick.min()) if len(thick) else 0.0
    p05 = float(np.percentile(thick, 5)) if len(thick) else 0.0
    if min_t < nozzle * 0.99:
        fails.append(f"thinnest wall {min_t:.2f} mm is below the {nozzle:g} mm nozzle")
    elif min_t < min_wall:
        warns.append(f"thinnest wall {min_t:.2f} mm is under {min_wall:g} mm: fewer than two perimeters")

    # Overhangs: downward faces closer to horizontal than 45 deg need support in PLA.
    down = mesh.face_normals[:, 2] < -np.cos(np.radians(45))
    down &= mesh.triangles_center[:, 2] > 0.3  # ignore faces resting on the bed
    over_area = float(mesh.area_faces[down].sum())
    over_pct = 100.0 * over_area / mesh.area if mesh.area else 0.0
    if over_area > 0.5 and over_pct > 2.0:
        warns.append(f"{over_pct:.1f}% of the surface ({over_area:.0f} mm2) overhangs past 45 deg: "
                     f"needs support or a redesign")

    # Footprint
    ext = mesh.extents
    if bed:
        bx, by = bed
        if ext[0] > bx or ext[1] > by:
            fails.append(f"footprint {ext[0]:.1f} x {ext[1]:.1f} mm exceeds the {bx:g} x {by:g} mm bed")

    # Report
    print(f"file        {path}")
    print(f"triangles   {len(mesh.faces):,}   vertices {len(mesh.vertices):,}   euler {mesh.euler_number}")
    print(f"watertight  {mesh.is_watertight}   winding {mesh.is_winding_consistent}   "
          f"open edges {open_edges}   non-manifold {non_manifold}")
    print(f"size        {ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm")
    print(f"volume      {mesh.volume / 1000:.2f} cm3   surface {mesh.area / 100:.1f} cm2")
    print(f"walls       min {min_t:.2f} mm   5th pct {p05:.2f} mm   nozzle {nozzle:g} mm")
    print(f"overhang    {over_area:.0f} mm2 ({over_pct:.1f}% of surface) past 45 deg")

    for label, items in (("FAIL", fails), ("WARN", warns), ("NOTE", notes)):
        for item in items:
            print(f"{label}  {item}")
    if not fails and not warns:
        print("PASS  ready for the slicer")

    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description="Print-readiness check for an STL")
    ap.add_argument("stl")
    ap.add_argument("--nozzle", type=float, default=0.4, help="nozzle diameter in mm")
    ap.add_argument("--min-wall", type=float, default=0.8, help="thinnest acceptable wall in mm")
    ap.add_argument("--bed", nargs=2, type=float, metavar=("X", "Y"), default=[256.0, 256.0],
                    help="bed size in mm (default: Bambu Lab A1, 256 x 256)")
    a = ap.parse_args()
    sys.exit(check(a.stl, a.nozzle, a.min_wall, a.bed))


if __name__ == "__main__":
    main()
