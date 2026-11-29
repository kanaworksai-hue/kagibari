# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Stitch layout: crochet rounds on an arbitrary triangle mesh.

Pure data step (no scene changes):
  1. densify a copy of the rest-pose mesh (longest-edge bisection, keeps triangles well shaped)
  2. geodesic-like distance from one start point per connected piece
     (edge Dijkstra, then vectorised triangle-unfolding relaxation = cheap fast-marching)
  3. iso-contours of the distance every `row_height` = crochet rounds (vectorised)
  4. each closed round gets an integer number of evenly spaced stitches
     (odd rounds shifted half a stitch, like real single crochet)
Output arrays are in the work space passed in (world-scaled local space).
"""
import heapq
import math

import bmesh
import bpy
import numpy as np


# --------------------------------------------------------------------------- mesh prep
def build_work_bmesh(mesh, scale_mat, target_edge, max_passes=24):
    """Triangulated copy of `mesh` in world-scaled space, densified until all edges <= target_edge.
    Each pass splits every face's longest edge (Rivara-style bisection: no sliver cascades) plus
    every edge longer than 2x the target (fast coarse reduction)."""
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.transform(scale_mat.to_4x4())
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-7)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-7, edges=bm.edges[:])
    bmesh.ops.delete(bm, geom=[e for e in bm.edges if not e.link_faces], context="EDGES")
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    scratch = bpy.data.meshes.new("_kgb_scratch")
    try:
        _drop_slivers(bm, scratch)
        stall = 0
        prev = (-1, math.inf)
        for _ in range(max_passes):
            co, E, _FV, FE = _arrays(bm, scratch)
            L = np.linalg.norm(co[E[:, 0]] - co[E[:, 1]], axis=1)
            if L.size == 0 or L.max() <= target_edge:
                break
            longest = FE[np.arange(len(FE)), L[FE].argmax(1)]
            mark = np.zeros(len(E), bool)
            mark[longest] = True
            mark &= L > target_edge
            mark |= L > 2.0 * target_edge
            # degenerate configurations never shrink: clean them, stop instead of exploding the face count
            nmark, lmax = int(mark.sum()), float(L.max())
            stuck = nmark >= prev[0] >= 0 and lmax >= prev[1] * 0.999
            stall = stall + 1 if stuck else 0
            prev = (nmark, lmax)
            if nmark == 0 or stall >= 2:
                break
            if stuck and _drop_slivers(bm, scratch):
                continue
            bm.edges.ensure_lookup_table()
            edges = bm.edges
            bmesh.ops.subdivide_edges(bm, edges=[edges[i] for i in np.flatnonzero(mark)], cuts=1, use_grid_fill=False)
            bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
        _drop_slivers(bm, scratch)
    finally:
        bpy.data.meshes.remove(scratch)
    bm.normal_update()
    bm.verts.index_update()
    bm.faces.index_update()
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    return bm


def _arrays(bm, scratch):
    """Vertex positions, edges, triangle verts and triangle edges of a triangulated bmesh, read
    through a scratch Mesh (foreach_get) instead of per-element Python loops."""
    bm.to_mesh(scratch)
    nv, ne, nl = len(scratch.vertices), len(scratch.edges), len(scratch.loops)
    co = np.zeros(nv * 3, np.float64)
    scratch.vertices.foreach_get("co", co)
    E = np.zeros(ne * 2, np.int64)
    scratch.edges.foreach_get("vertices", E)
    FV = np.zeros(nl, np.int64)
    scratch.loops.foreach_get("vertex_index", FV)
    FE = np.zeros(nl, np.int64)
    scratch.loops.foreach_get("edge_index", FE)
    return co.reshape(-1, 3), E.reshape(-1, 2), FV.reshape(-1, 3), FE.reshape(-1, 3)


def _drop_slivers(bm, scratch, ratio=1e-4):
    """Delete (near) collinear triangles and duplicate faces. Splitting the long edge of a collinear
    triangle makes stacked duplicate faces that double every pass (seen on an AI-generated quadruped).
    Returns True if something was deleted."""
    if len(bm.faces) == 0:
        return False
    co, _E, F, _FE = _arrays(bm, scratch)
    a, b, c = co[F[:, 0]], co[F[:, 1]], co[F[:, 2]]
    area2 = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    l2 = np.max([((b - a) ** 2).sum(1), ((c - b) ** 2).sum(1), ((a - c) ** 2).sum(1)], axis=0)
    bad = area2 <= ratio * l2
    _u, first = np.unique(np.sort(F, axis=1), axis=0, return_index=True)
    dup = np.ones(len(F), bool)
    dup[first] = False
    kill = np.flatnonzero(bad | dup)
    if not len(kill):
        return False
    bm.faces.ensure_lookup_table()
    faces = bm.faces
    bmesh.ops.delete(bm, geom=[faces[i] for i in kill], context="FACES_ONLY")
    bmesh.ops.delete(bm, geom=[e for e in bm.edges if not e.link_faces], context="EDGES")
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    return True


def mesh_arrays(bm):
    scratch = bpy.data.meshes.new("_kgb_scratch")
    try:
        co, _E, F, _FE = _arrays(bm, scratch)
        nrm = np.zeros(len(co) * 3, np.float64)
        scratch.vertex_normals.foreach_get("vector", nrm)
    finally:
        bpy.data.meshes.remove(scratch)
    return co, nrm.reshape(-1, 3), F


# --------------------------------------------------------------------------- distance field
def _components(n, E):
    parent = np.arange(n)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for a, b in E:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    return np.array([find(i) for i in range(n)])


def _edges(F):
    E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]])
    E.sort(axis=1)
    n = int(F.max()) + 1 if F.size else 1
    key = np.unique(E[:, 0] * n + E[:, 1])
    return np.column_stack([key // n, key % n])


def pick_poles(co, F, axis=None, point=None, min_piece_verts=8):
    """One start vertex per connected piece.

    axis:  vector -> vertex furthest along it; None -> along the piece's longest bbox axis (+ side)
    point: vector -> the piece containing the vertex nearest to `point` starts there instead
    """
    E = _edges(F)
    comp = _components(len(co), E.tolist())
    poles = []
    cursor_piece, cursor_vert = -1, -1
    if point is not None:
        cursor_vert = int(np.argmin(((co - np.asarray(point)) ** 2).sum(1)))
        cursor_piece = comp[cursor_vert]
    used = np.zeros(len(co), bool)
    used[F.ravel()] = True
    for c in np.unique(comp[used]):
        idx = np.nonzero((comp == c) & used)[0]
        if len(idx) < min_piece_verts:
            continue
        if c == cursor_piece:
            poles.append(cursor_vert)
            continue
        pc = co[idx]
        if axis is None:
            ext = pc.max(0) - pc.min(0)
            ax = np.zeros(3)
            ax[int(np.argmax(ext))] = 1.0
        else:
            ax = np.asarray(axis, dtype=np.float64)
        poles.append(int(idx[np.argmax(pc @ ax)]))
    return poles


def distance_field(co, F, poles, relax_iters=60):
    """Approximate geodesic distance from the nearest pole (same piece). Unreached = inf."""
    n = len(co)
    E = _edges(F)
    L = np.linalg.norm(co[E[:, 0]] - co[E[:, 1]], axis=1)
    order = np.argsort(np.concatenate([E[:, 0], E[:, 1]]), kind="stable")
    src = np.concatenate([E[:, 0], E[:, 1]])[order]
    dst = np.concatenate([E[:, 1], E[:, 0]])[order].tolist()
    wl = np.concatenate([L, L])[order].tolist()
    start = np.searchsorted(src, np.arange(n + 1)).tolist()
    dist = [math.inf] * n
    pq = []
    for p in poles:
        dist[p] = 0.0
        pq.append((0.0, p))
    heapq.heapify(pq)
    pop, push = heapq.heappop, heapq.heappush
    while pq:
        d, i = pop(pq)
        if d > dist[i]:
            continue
        for j in range(start[i], start[i + 1]):
            o = dst[j]
            nd = d + wl[j]
            if nd < dist[o]:
                dist[o] = nd
                push(pq, (nd, o))
    dist = np.array(dist)

    # relaxation: for every triangle corner C with neighbours A, B, the distance a planar wave
    # through A (dA) and B (dB) would reach C. Edge paths overestimate (zig-zag); this removes it.
    pole_mask = np.zeros(n, bool)
    pole_mask[poles] = True
    corners = []
    allC = np.concatenate([F[:, 0], F[:, 1], F[:, 2]])
    corder = np.argsort(allC, kind="stable")
    cstart = np.flatnonzero(np.r_[True, np.diff(allC[corder]) != 0])
    cvert = allC[corder][cstart]
    for k in range(3):
        C, A, B = F[:, k], F[:, (k + 1) % 3], F[:, (k + 2) % 3]
        pA, pB, pC = co[A], co[B], co[C]
        ab = pB - pA
        c = np.linalg.norm(ab, axis=1) + 1e-15
        ex = ab / c[:, None]
        ac = pC - pA
        cx = (ac * ex).sum(1)
        cy = np.linalg.norm(ac - cx[:, None] * ex, axis=1)
        corners.append((C, A, B, c, cx, cy))
    for _ in range(relax_iters):
        best = dist.copy()
        cands = []
        for C, A, B, c, cx, cy in corners:
            dA, dB = dist[A], dist[B]
            ok = np.isfinite(dA) & np.isfinite(dB)
            dA0, dB0 = np.where(ok, dA, 0.0), np.where(ok, dB, 0.0)
            sx = (dA0 ** 2 - dB0 ** 2 + c ** 2) / (2 * c)
            s2 = dA0 ** 2 - sx ** 2
            valid = ok & (s2 >= 0) & (cy > 1e-15)
            sy = -np.sqrt(np.where(valid, s2, 0.0))
            t = -sy / np.where(valid, cy - sy, 1.0)
            xcross = sx + t * (cx - sx)
            through = valid & (xcross >= 0) & (xcross <= c)
            cands.append(np.where(through, np.hypot(cx - sx, cy - sy), np.inf))
        per_vert = np.minimum.reduceat(np.concatenate(cands)[corder], cstart)
        best[cvert] = np.minimum(best[cvert], per_vert)
        best[pole_mask] = 0.0
        fin = np.isfinite(dist)
        change = float((dist[fin] - best[fin]).max()) if fin.any() else 0.0
        dist = best
        if change < 1e-8:
            break
    return dist


# --------------------------------------------------------------------------- contours (vectorised)
def contour_segments(co, nrm, F, dist, row_h, payload_fn=None):
    """Iso-line segments of `dist` at every multiple of row_h.

    Returns dict of arrays, one row per segment:
      level, keyA, keyB (crossed edge ids), pA, pB, nA, nB, uA, uB (payload rows), grad
    payload_fn(face_idx, corner_a, corner_b, t) -> (k, P) array
    """
    n = len(co)
    D = dist[F]                                     # (m,3)
    fin = np.isfinite(D).all(1)
    lo, hi = D.min(1), D.max(1)
    k0 = np.maximum(np.ceil(lo / row_h), 1)
    k1 = np.floor(hi / row_h)
    cnt = np.where(fin, np.maximum(k1 - k0 + 1, 0), 0).astype(np.int64)
    fidx = np.repeat(np.arange(len(F)), cnt)
    if len(fidx) == 0:
        return None
    off = np.arange(len(fidx)) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    level = (k0[fidx] + off).astype(np.int64)
    Lv = level * row_h + 1e-9
    Df = D[fidx]
    ends = []  # for each of the 3 edges: crossing mask, t
    for a, b in ((0, 1), (1, 2), (2, 0)):
        da, db = Df[:, a], Df[:, b]
        cross = (da - Lv) * (db - Lv) < 0
        t = np.where(cross, (Lv - da) / np.where(cross, db - da, 1.0), 0.0)
        ends.append((a, b, cross, t))
    nc = sum(e[2].astype(np.int64) for e in ends)
    keep = nc == 2
    # first and second crossed edge per segment
    pick = []
    for which in (0, 1):
        ca = np.zeros(len(fidx), np.int64)
        cb = np.zeros(len(fidx), np.int64)
        tt = np.zeros(len(fidx))
        found = np.zeros(len(fidx), np.int64)
        for a, b, cross, t in ends:
            sel = cross & (found == which)
            ca[sel], cb[sel], tt[sel] = a, b, t[sel]
            found += cross
        pick.append((ca, cb, tt))
    fidx, level = fidx[keep], level[keep]
    out = {"level": level}
    rows = np.arange(len(fidx))
    for tag, (ca, cb, tt) in zip("AB", pick):
        ca, cb, tt = ca[keep], cb[keep], tt[keep]
        va, vb = F[fidx, ca], F[fidx, cb]
        out["key" + tag] = np.minimum(va, vb) * n + np.maximum(va, vb)
        out["p" + tag] = co[va] + (co[vb] - co[va]) * tt[:, None]
        out["n" + tag] = nrm[va] + (nrm[vb] - nrm[va]) * tt[:, None]
        out["u" + tag] = payload_fn(fidx, ca, cb, tt) if payload_fn else np.zeros((len(rows), 0))
    imax, imin = D[fidx].argmax(1), D[fidx].argmin(1)
    out["grad"] = co[F[fidx, imax]] - co[F[fidx, imin]]
    return out


def chain_level(seg, rows):
    """Join the segments `rows` (same level) sharing edge keys into polylines.
    Returns [(point_rows, closed)] where point_rows = [(row, 'A'|'B')], oriented so that
    normal x tangent points up the distance field."""
    adj = {}
    keyA, keyB = seg["keyA"], seg["keyB"]
    for r in rows:
        ka, kb = int(keyA[r]), int(keyB[r])
        adj.setdefault(ka, []).append((kb, r, "B", "A"))
        adj.setdefault(kb, []).append((ka, r, "A", "B"))
    seen = set()
    out = []

    def walk(s):
        pts, g_row = [], None
        cur, prev = s, None
        while True:
            seen.add(cur)
            nxt = None
            for kn, r, end_next, end_cur in adj[cur]:
                if not pts:
                    pts.append((r, end_cur))
                    g_row = r
                if kn != prev and kn not in seen:
                    nxt = (kn, r, end_next)
                    break
            if nxt is None:
                closed = len(pts) > 2 and any(kn == s for kn, *_ in adj[cur])
                return pts, g_row, closed
            prev, cur = cur, nxt[0]
            pts.append((nxt[1], nxt[2]))

    for s in [k for k, v in adj.items() if len(v) == 1] + list(adj.keys()):
        if s in seen:
            continue
        pts, g_row, closed = walk(s)
        if len(pts) < 2:
            continue
        p0 = seg["p" + pts[0][1]][pts[0][0]]
        p1 = seg["p" + pts[1][1]][pts[1][0]]
        n0 = seg["n" + pts[0][1]][pts[0][0]]
        if np.dot(np.cross(n0, p1 - p0), seg["grad"][g_row]) < 0:
            pts.reverse()
        out.append((pts, closed))
    return out


# --------------------------------------------------------------------------- resampling
def resample_round(P, N, U, closed, spacing, odd, min_stitches=3):
    """Evenly spaced stitches on one polyline. P,N (k,3), U (k,payload).
    Returns positions, normals, tangents, payload rows."""
    if closed:
        P = np.vstack([P, P[:1]])
        N = np.vstack([N, N[:1]])
        U = np.vstack([U, U[:1]])
    seg = P[1:] - P[:-1]
    sl = np.linalg.norm(seg, axis=1)
    total = sl.sum()
    if total < 1e-9:
        return None
    if closed:
        n = max(min_stitches, int(round(total / spacing)))
        step = total / n
        phase = 0.5 * step if odd else 0.0
    else:
        n = max(1, int(total / spacing))
        step = spacing
        phase = 0.5 * (total - (n - 1) * step)
    s = phase + step * np.arange(n)
    s = s[s <= total]
    cum = np.concatenate([[0.0], np.cumsum(sl)])
    i = np.clip(np.searchsorted(cum, s, side="right") - 1, 0, len(sl) - 1)
    t = np.clip((s - cum[i]) / np.maximum(sl[i], 1e-15), 0, 1)
    pos = P[i] + seg[i] * t[:, None]
    nr = N[i] + (N[i + 1] - N[i]) * t[:, None]
    tan = seg[i] / np.maximum(sl[i], 1e-15)[:, None]
    pay = np.where((t < 0.5)[:, None], U[i], U[i + 1]) if U.shape[1] else U[i]
    good = (np.linalg.norm(nr, axis=1) > 1e-9) & (sl[i] > 1e-12)
    return pos[good], nr[good], tan[good], pay[good]


def layout_stitches(co, nrm, F, poles, stitch_w, row_h, payload_fn=None, relax_iters=60):
    dist = distance_field(co, F, poles, relax_iters)
    seg = contour_segments(co, nrm, F, dist, row_h, payload_fn)
    res = {"co": [], "normal": [], "tangent": [], "round": [], "payload": []}
    if seg is not None:
        order = np.argsort(seg["level"], kind="stable")
        levels = seg["level"][order]
        bounds = np.flatnonzero(np.diff(levels)) + 1
        for rows in np.split(order, bounds):
            k = int(seg["level"][rows[0]])
            for pts, closed in chain_level(seg, rows.tolist()):
                r = np.array([p[0] for p in pts])
                isA = np.array([p[1] == "A" for p in pts])[:, None]
                P = np.where(isA, seg["pA"][r], seg["pB"][r])
                N = np.where(isA, seg["nA"][r], seg["nB"][r])
                U = np.where(isA, seg["uA"][r], seg["uB"][r])
                out = resample_round(P, N, U, closed, stitch_w, k % 2 == 1)
                if out is None or len(out[0]) == 0:
                    continue
                pos, nr, tan, pay = out
                nr = nr / np.linalg.norm(nr, axis=1, keepdims=True)
                tan = tan - nr * (tan * nr).sum(1, keepdims=True)
                ok = np.linalg.norm(tan, axis=1) > 1e-9
                tan = tan[ok] / np.linalg.norm(tan[ok], axis=1, keepdims=True)
                res["co"].append(pos[ok])
                res["normal"].append(nr[ok])
                res["tangent"].append(tan)
                res["round"].append(np.full(ok.sum(), k, np.int32))
                res["payload"].append(pay[ok])
    out = {}
    for key, width in (("co", 3), ("normal", 3), ("tangent", 3)):
        out[key] = np.concatenate(res[key]) if res[key] else np.zeros((0, width))
    out["round"] = np.concatenate(res["round"]) if res["round"] else np.zeros(0, np.int32)
    out["payload"] = np.concatenate(res["payload"]) if res["payload"] else np.zeros((0, 0))
    out["dist"] = dist
    return out
