# Design & Interaction Conventions

## Card Navigation & Hyperlinks

1. **Publications (`publications`)**:
   - **Card Action**: Clicking the card/title navigates directly to the project website (`entryDestination(item, 'Website')` via `publication-main-link::after`).
   - **Text Links**: Do **not** render a separate standalone text link for "Website". Only render secondary/supplementary links (e.g. `ArXiv`, `Twitter`, `Live Demo`, `Code`).

2. **Project Highlights (`projects`)**:
   - **Card Action**: Clicking the card/title navigates directly to the project git repository (`entryDestination(item, 'Code')` via `publication-main-link::after`).
   - **Text Links**: Do **not** render a separate standalone text link for "Code" / repository. Only render secondary links if specified (e.g. `Twitter (co-training)`, `Twitter (infra)`).

3. **Media & Assets**:
   - Web video thumbnails (MP4) should be lightweight (ideally < 2MB, 640px width, 8-bit `yuv420p`, `-an` no audio, faststart enabled) for smooth looping and autoplay via `LazyVideo`.
