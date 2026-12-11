# Ambiguous Cube Flip

A Python/Tkinter demonstration of the **Necker Cube** optical illusion — one of the most well-known examples of visual ambiguity in perception science.

## What Is It?

A wireframe cube drawn without any depth cues (shading, perspective, occlusion) is visually ambiguous. Your brain can interpret the same image in **two distinct depth orientations** — and it will occasionally "flip" between them involuntarily. This app makes that flip explicit and interactive.

## Features

| Feature | Description |
|---|---|
| Wireframe cube | 8 vertices, 12 edges drawn on a Tkinter Canvas |
| Edge Highlight Toggle | Switches between Depth Interpretation A and B |
| Interpretation A | Front-face edges highlighted in cyan |
| Interpretation B | Back-face edges highlighted in orange (appear as the new "front") |
| Reset button | Returns to Interpretation A |
| Orientation label | Updates to reflect the current depth interpretation |

## How to Run

Requires **Python 3** with Tkinter (included in the standard library).

```bash
python main.py
```

## File Structure

```
Ambiguous_Cube_Flip/
├── main.py       # All application code
└── README.md     # This file
```

## Dependencies

- Python 3.x (standard library only)
- `tkinter` (ships with Python on Windows, macOS, and most Linux distros)

No third-party packages are required.

## The Illusion Explained

The cube is drawn as a simple wireframe projection. Because no face is explicitly drawn in front of any other, both the following interpretations are geometrically consistent with the image:

- **Interpretation A** — the square on the lower-right is the nearest face.
- **Interpretation B** — the square on the upper-left is the nearest face.

By highlighting different sets of edges with a contrasting colour and thicker lines, the app nudges your visual system toward one interpretation at a time — demonstrating how top-down attention can resolve (or flip) perceptual ambiguity.
