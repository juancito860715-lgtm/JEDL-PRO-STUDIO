---
id: visual-style-and-camera-direction
version: 1.0.0
domains: [art-direction, visual-style, cinematography, camera-animation, composition, materials, continuity]
source: curated-reference
---

# Visual Style Packages and Cinematic Camera Direction

## Purpose
Use this Skill when planning JEDL projects that need selectable, persistent visual styles or directed camera animation. Keep the visual language renderer-neutral; do not assume Blender, Three.js, Babylon.js, PixiJS or any single engine is the final renderer.

## Style package model
A style is a versioned profile, not a prompt label. Every StylePackage should declare:
- stable ID, display name, version and supported render domains (2D, 2.5D, 3D, compositing);
- shape/proportion language, silhouette rules and detail density;
- palette, value range, contrast and color-management intent;
- material model (PBR, stepped/toon, painted albedo, paper/clay/fabric cues);
- lighting and shadow grammar;
- outline/contour policy, texture treatment and post-process stack;
- character, environment and prop constraints;
- reference anchors, provenance, rights and locked continuity properties;
- renderer adapters, quality tiers, required assets and known limitations.

Separate a global project look from per-character, per-environment and per-shot overrides. Every shot inherits the approved global look and relevant identity/environment anchors. Changes to locked style properties require an explicit override reason and approval.

## Starter style families
Implement these as distinct, selectable packages. These are broad art-direction families, not claims of affiliation with any studio or brand.

### Realistic / photoreal PBR
- Real-world scale and photographic references.
- Physically plausible base color, metallic, roughness, normal and transmission values.
- High-to-low detail baking where useful; micro-detail belongs in textures at distance.
- Lighting and exposure must preserve believable material response.
- Record LOD/texture budgets per device profile.

### Cartoon / 3D family-animation
- Strong readable silhouettes and intentional shape language.
- Exaggerated but coherent proportions; expressive poses and facial readability.
- Graphic color design, controlled specular response and soft or stepped shading as the chosen sublook requires.
- Character motion needs anticipation, clear arcs, squash/stretch where appropriate, follow-through and secondary motion.
- Do not use primitive geometric stand-ins as final characters.

### Anime / cel-shaded
- Clear silhouettes, designed hair masses and style-consistent proportions.
- Two to four tonal bands per material, hard shadow boundaries and deliberate highlights.
- Optional outlines via inverted hull, Freestyle or equivalent adapter.
- Keep line weight and palette consistent across shots.

### Stylized / NPR
- Deliberate shape language, limited palette and controlled exaggeration.
- Hand-painted albedo or stepped shading may replace photoreal PBR.
- Keep detail in textures and silhouette, not noisy micro-geometry.
- Avoid accidental mixing of realistic materials and stylized proportions.

### Hand-painted / painterly
- Brushwork and pigment character in albedo; geometry supports the painted surface.
- Watercolor: paper grain, soft washes and controlled edge bleed.
- Oil/gouache: visible stroke direction, richer pigment and restrained specular.
- Keep the painting treatment consistent across character, environment and props.

### Stop-motion / craft
- Clay, paper, felt, plush or wooden-puppet material cues.
- Subtle seams, fingerprints and handmade irregularities.
- Practical-looking light and deliberate stepped motion only when artistically intended.

## Cinematic camera track
Represent camera direction as data on the same absolute-time timeline as character animation, dialogue, sound and subtitles. A camera shot should carry:
- shot ID, start/end time or frame, shot size, angle, lens/focal length, sensor/FOV and aspect ratio;
- camera transform or path, target/look-at anchor, focus distance and optional depth of field;
- named move (locked, dolly-in/out, truck, pan, tilt, orbit, crane, tracking, handheld, push-pull, aerial/FPV);
- path controls, easing/acceleration, duration, start/mid/end framing constraints and subject tracking;
- transition/cut intent, screen direction, eyeline, axis and geography continuity;
- deterministic evaluation from absolute timeline time, so frames can render out of order without drift.

### Camera craft rules
- Every move must have narrative motivation; use a locked camera when no move improves the story.
- Establish geography before fast action; preserve axis, eyelines, screen direction and spatial relationships across cuts.
- Choose lens by intent: wide establishing, natural scene, portrait compression or long-lens isolation; do not default to one focal length.
- Use motivated dolly, orbit, crane, pan/tilt, tracking or restrained handheld; define start/end frames and easing.
- Validate framing at the beginning, middle and end of each move; protect headroom, lead room, silhouettes and safe areas.
- Keep camera motion smooth and deterministic; no frame-rate-dependent updates or unseeded noise.
- Coordinate camera, blocking, lighting, pacing, transitions and sound; avoid decorative motion that obscures the action.

## Implementation boundary
This Skill is reference guidance only. It does not install or execute a renderer, camera-control service, Blender MCP, Remotion, Three.js, Babylon.js, shaders, models, assets or APIs. Implement StylePackage and CameraTrack contracts first, then renderer adapters and tests. Every visual family needs a real rendered sample and continuity review before it is marked supported.
