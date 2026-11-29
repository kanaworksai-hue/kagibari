# Changelog

## 1.0.0 — 2026-11-29

First public release.

- **Crochetify:** covers the active mesh with crochet stitches in one click. Every separate piece starts from its own
  magic ring; rounds follow the surface outward (approximate geodesic distance), each round has a whole number of
  stitches and every other round is offset by half a stitch.
- **Two looks:** Crochet (V-shaped yarn stitches with a light fibre halo) and Plush (dense fur over the stitches).
- **Yarn colours** from the material's Base Color (image textures sampled by UV), a colour attribute or a single
  colour, reduced to a chosen number of yarn colours (k-means).
- **Follows deformation:** the stitches stay on the surface under armatures, shape keys and other deforming
  modifiers; Crochetify works from the rest pose.
- **Live look** settings (yarn thickness, stitch puff, size and angle jitter, stuffed core, fuzz density, length,
  thickness and spread) without a rebuild. Rebuild and Remove Crochet; the original object is kept.
- Very dense meshes (e.g. from AI 3D generators) are thinned out automatically before the layout; degenerate
  triangles don't stall it.
- Warning for non-uniform object scale.
- UI in English, 日本語, 简体中文 and 한국어 (follows Blender's language); About panel with links.
- `agent/kagibari_agent.py`: command line for AI agents (install, import a model, crochet, live look inputs, preview
  render, save).
