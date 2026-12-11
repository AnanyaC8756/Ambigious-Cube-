"""
Ambiguous Cube Flip
-------------------
A Tkinter demonstration of the Necker Cube optical illusion.
The same wireframe cube can be perceived in two depth orientations.
"""

import tkinter as tk

# ---------------------------------------------------------------------------
# Cube geometry – 8 vertices projected onto a 2-D canvas (isometric-style)
# ---------------------------------------------------------------------------
# Front face (z=near): vertices 0-3
# Back face  (z=far):  vertices 4-7
#
#   3 ---- 2        7 ---- 6
#   |      |        |      |
#   0 ---- 1        4 ---- 5
#
# The "front" face sits lower-right; the "back" face sits upper-left,
# giving the classic ambiguous-cube appearance.

OFFSET_X = 60   # horizontal shift between front & back face
OFFSET_Y = 40   # vertical   shift between front & back face
SIDE     = 160  # side length of each square face

def make_vertices(cx: int, cy: int):
    """Return 8 (x, y) tuples centred around (cx, cy)."""
    hw = SIDE // 2
    hh = SIDE // 2
    ox, oy = OFFSET_X // 2, OFFSET_Y // 2

    # Front face  (lower-right)
    v0 = (cx + hw - ox, cy + hh + oy)   # bottom-left  of front
    v1 = (cx + hw + ox, cy + hh - oy)   # bottom-right of front  (actually bottom-right shifts up due to iso)
    v2 = (cx - hw + ox, cy - hh - oy)   # (unused directly; rebuilt below)
    v3 = (cx - hw - ox, cy - hh + oy)   # (unused directly; rebuilt below)

    # Rebuild cleanly using front-face anchor
    fl = cx - SIDE // 2           # front-face left  x
    fr = cx + SIDE // 2           # front-face right x
    ft = cy - SIDE // 2           # front-face top   y
    fb = cy + SIDE // 2           # front-face bottom y

    # Back face offset (upper-left in 2-D projection)
    bl = fl - OFFSET_X
    br = fr - OFFSET_X
    bt = ft - OFFSET_Y
    bb = fb - OFFSET_Y

    # Vertices:  front-face corners (0-3), back-face corners (4-7)
    #   front: 0=bottom-left, 1=bottom-right, 2=top-right, 3=top-left
    #   back:  4=bottom-left, 5=bottom-right, 6=top-right, 7=top-left
    vertices = [
        (fl, fb),  # 0 front bottom-left
        (fr, fb),  # 1 front bottom-right
        (fr, ft),  # 2 front top-right
        (fl, ft),  # 3 front top-left
        (bl, bb),  # 4 back  bottom-left
        (br, bb),  # 5 back  bottom-right
        (br, bt),  # 6 back  top-right
        (bl, bt),  # 7 back  top-left
    ]
    return vertices


# All 12 edges of a cube: (vertex_index_a, vertex_index_b)
ALL_EDGES = [
    # Front face
    (0, 1), (1, 2), (2, 3), (3, 0),
    # Back face
    (4, 5), (5, 6), (6, 7), (7, 4),
    # Connecting edges
    (0, 4), (1, 5), (2, 6), (3, 7),
]

# ---------------------------------------------------------------------------
# Two interpretations differ in WHICH connecting edges are "front-facing"
# (i.e., appear as if they belong to the face closest to the viewer).
# ---------------------------------------------------------------------------
INTERP_A_HIGHLIGHT = {
    # Front face edges  → "nearest" face
    (0, 1), (1, 2), (2, 3), (3, 0),
    # Two connecting edges that complete the "front" face in A
    (0, 4), (3, 7),
}

INTERP_B_HIGHLIGHT = {
    # Back face edges  → "nearest" face in the flipped interpretation
    (4, 5), (5, 6), (6, 7), (7, 4),
    # Two connecting edges that complete the "front" face in B
    (1, 5), (2, 6),
}

LABEL_A = "Depth Interpretation A"
LABEL_B = "Depth Interpretation B"

# Colours
BG_COLOR       = "#1a1a2e"
CANVAS_COLOR   = "#16213e"
EDGE_COLOR     = "#4a4a7a"        # dim edges
HIGHLIGHT_A    = "#00d4ff"        # cyan  – interpretation A
HIGHLIGHT_B    = "#ff6b35"        # orange – interpretation B
TEXT_COLOR     = "#e0e0e0"
BTN_BG         = "#2d2d5e"
BTN_FG         = "#e0e0e0"
BTN_ACTIVE_BG  = "#4a4a9e"


class AmbiguousCubeApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Ambiguous Cube Flip")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.interpretation = "A"   # current state
        self._build_ui()
        self._draw_cube()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------
    def _build_ui(self):
        # Title
        tk.Label(
            self.root,
            text="Ambiguous Cube Flip",
            font=("Helvetica", 18, "bold"),
            bg=BG_COLOR, fg=TEXT_COLOR,
        ).pack(pady=(18, 4))

        # Explanation
        tk.Label(
            self.root,
            text=(
                "This wireframe cube is visually ambiguous — the same image\n"
                "can be perceived in two distinct depth orientations.\n"
                "Toggle between them using the button below."
            ),
            font=("Helvetica", 10),
            bg=BG_COLOR, fg="#a0a0c0",
            justify="center",
        ).pack(pady=(0, 10))

        # Canvas
        self.canvas = tk.Canvas(
            self.root,
            width=420, height=340,
            bg=CANVAS_COLOR,
            highlightthickness=1,
            highlightbackground="#3a3a6a",
        )
        self.canvas.pack(padx=20, pady=0)

        # Orientation label
        self.orient_var = tk.StringVar(value=LABEL_A)
        self.orient_label = tk.Label(
            self.root,
            textvariable=self.orient_var,
            font=("Helvetica", 13, "bold"),
            bg=BG_COLOR, fg=HIGHLIGHT_A,
        )
        self.orient_label.pack(pady=(10, 6))

        # Legend
        legend_frame = tk.Frame(self.root, bg=BG_COLOR)
        legend_frame.pack(pady=(0, 8))
        tk.Label(legend_frame, text="● Highlighted edges", font=("Helvetica", 9),
                 bg=BG_COLOR, fg=HIGHLIGHT_A).pack(side=tk.LEFT, padx=6)
        tk.Label(legend_frame, text="● Background edges", font=("Helvetica", 9),
                 bg=BG_COLOR, fg=EDGE_COLOR).pack(side=tk.LEFT, padx=6)

        # Buttons
        btn_frame = tk.Frame(self.root, bg=BG_COLOR)
        btn_frame.pack(pady=(4, 18))

        btn_style = dict(
            font=("Helvetica", 11, "bold"),
            bg=BTN_BG, fg=BTN_FG,
            activebackground=BTN_ACTIVE_BG,
            activeforeground=BTN_FG,
            relief=tk.FLAT,
            padx=18, pady=7,
            cursor="hand2",
            bd=0,
        )

        self.toggle_btn = tk.Button(
            btn_frame,
            text="Toggle Edge Highlight",
            command=self._toggle,
            **btn_style,
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=8)

        self.reset_btn = tk.Button(
            btn_frame,
            text="Reset",
            command=self._reset,
            **btn_style,
        )
        self.reset_btn.pack(side=tk.LEFT, padx=8)

    # ------------------------------------------------------------------
    # Drawing
    # ------------------------------------------------------------------
    def _draw_cube(self):
        self.canvas.delete("all")

        cw = int(self.canvas["width"])
        ch = int(self.canvas["height"])
        cx, cy = cw // 2 + 20, ch // 2 + 10   # slight offset for balance

        vertices = make_vertices(cx, cy)

        highlight_set = INTERP_A_HIGHLIGHT if self.interpretation == "A" else INTERP_B_HIGHLIGHT
        highlight_color = HIGHLIGHT_A if self.interpretation == "A" else HIGHLIGHT_B

        # Draw dim edges first so highlights render on top
        for a, b in ALL_EDGES:
            edge_key = (min(a, b), max(a, b))
            norm_hl  = {(min(x, y), max(x, y)) for x, y in highlight_set}
            if edge_key not in norm_hl:
                x0, y0 = vertices[a]
                x1, y1 = vertices[b]
                self.canvas.create_line(
                    x0, y0, x1, y1,
                    fill=EDGE_COLOR, width=1.5,
                    capstyle=tk.ROUND,
                )

        # Draw highlighted edges on top
        norm_hl = {(min(x, y), max(x, y)) for x, y in highlight_set}
        for a, b in ALL_EDGES:
            edge_key = (min(a, b), max(a, b))
            if edge_key in norm_hl:
                x0, y0 = vertices[a]
                x1, y1 = vertices[b]
                self.canvas.create_line(
                    x0, y0, x1, y1,
                    fill=highlight_color, width=3,
                    capstyle=tk.ROUND,
                )

        # Draw vertex dots
        for vx, vy in vertices:
            r = 4
            self.canvas.create_oval(
                vx - r, vy - r, vx + r, vy + r,
                fill=highlight_color, outline="",
            )

    # ------------------------------------------------------------------
    # Button handlers
    # ------------------------------------------------------------------
    def _toggle(self):
        self.interpretation = "B" if self.interpretation == "A" else "A"
        self._refresh()

    def _reset(self):
        self.interpretation = "A"
        self._refresh()

    def _refresh(self):
        if self.interpretation == "A":
            self.orient_var.set(LABEL_A)
            self.orient_label.configure(fg=HIGHLIGHT_A)
        else:
            self.orient_var.set(LABEL_B)
            self.orient_label.configure(fg=HIGHLIGHT_B)
        self._draw_cube()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main():
    root = tk.Tk()
    AmbiguousCubeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
