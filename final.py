import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="3D Tic-Tac-Toe",
    page_icon="🎮",
    layout="wide",
)

# --- Palette (Dark Green & Red) ---
BG_COLOR = "#06120B"
BASE_COLOR = "#0A1F14"
TILE_COLOR = "#133B25"
WIN_X_TILE = "#8E1B2B"
WIN_O_TILE = "#147A4B"
X_COLOR = "#FF2E43"
O_COLOR = "#34D399"
TEXT_COLOR = "#86EFAC"

# --- Game Logic ---
def check_winner(b):
    for r in range(3):
        s = np.sum(b[r, :])
        if s == 3:
            return "X", [(r, 0), (r, 1), (r, 2)]
        if s == -3:
            return "O", [(r, 0), (r, 1), (r, 2)]

    for c in range(3):
        s = np.sum(b[:, c])
        if s == 3:
            return "X", [(0, c), (1, c), (2, c)]
        if s == -3:
            return "O", [(0, c), (1, c), (2, c)]

    diag = np.trace(b)
    if diag == 3:
        return "X", [(0, 0), (1, 1), (2, 2)]
    if diag == -3:
        return "O", [(0, 0), (1, 1), (2, 2)]

    anti = np.trace(np.fliplr(b))
    if anti == 3:
        return "X", [(0, 2), (1, 1), (2, 0)]
    if anti == -3:
        return "O", [(0, 2), (1, 1), (2, 0)]

    if 0 not in b:
        return "DRAW", []

    return None, []

def reset_game():
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None
    st.session_state.win_cells = []

# --- 3D Mesh Builders (Pure Python + Plotly) ---
BOX_I = [0, 0, 4, 4, 0, 0, 1, 1, 2, 2, 3, 3]
BOX_J = [2, 3, 5, 6, 1, 5, 2, 6, 3, 7, 0, 4]
BOX_K = [1, 2, 6, 7, 5, 4, 6, 5, 7, 6, 4, 7]

def add_box(fig, x0, x1, y0, y1, z0, z1, color, specular=0.5, roughness=0.4):
    xs = [x0, x1, x1, x0, x0, x1, x1, x0]
    ys = [y0, y0, y1, y1, y0, y0, y1, y1]
    zs = [z0, z0, z0, z0, z1, z1, z1, z1]
    fig.add_trace(
        go.Mesh3d(
            x=xs,
            y=ys,
            z=zs,
            i=BOX_I,
            j=BOX_J,
            k=BOX_K,
            color=color,
            flatshading=True,
            lighting=dict(
                ambient=0.5,
                diffuse=0.85,
                specular=specular,
                roughness=roughness,
                fresnel=0.3,
            ),
            lightposition=dict(x=1.5, y=-2.5, z=4.5),
            hoverinfo="skip",
            showscale=False,
        )
    )

def add_rotated_bar(fig, cx, cy, z0, z1, length, width, angle_deg, color):
    hl, hw = length / 2, width / 2
    theta = np.radians(angle_deg)
    cos_t, sin_t = np.cos(theta), np.sin(theta)
    corners = [(-hl, -hw), (hl, -hw), (hl, hw), (-hl, hw)]
    rx = [cx + lx * cos_t - ly * sin_t for lx, ly in corners]
    ry = [cy + lx * sin_t + ly * cos_t for lx, ly in corners]
    fig.add_trace(
        go.Mesh3d(
            x=rx + rx,
            y=ry + ry,
            z=[z0] * 4 + [z1] * 4,
            i=BOX_I,
            j=BOX_J,
            k=BOX_K,
            color=color,
            flatshading=True,
            lighting=dict(
                ambient=0.45,
                diffuse=0.9,
                specular=0.85,
                roughness=0.2,
                fresnel=0.45,
            ),
            lightposition=dict(x=1.5, y=-2.5, z=4.5),
            hoverinfo="skip",
            showscale=False,
        )
    )

def add_3d_x(fig, cx, cy):
    # Tiny height offset avoids flickering where the two bars cross
    add_rotated_bar(fig, cx, cy, 0.115, 0.34, 0.72, 0.15, 45, X_COLOR)
    add_rotated_bar(fig, cx, cy, 0.105, 0.35, 0.72, 0.15, -45, X_COLOR)

def add_3d_o(fig, cx, cy):
    major_r = 0.27
    minor_r = 0.088
    u = np.linspace(0, 2 * np.pi, 36)
    v = np.linspace(0, 2 * np.pi, 20)
    U, V = np.meshgrid(u, v)

    xs = cx + (major_r + minor_r * np.cos(V)) * np.cos(U)
    ys = cy + (major_r + minor_r * np.cos(V)) * np.sin(U)
    zs = (0.105 + minor_r) + minor_r * np.sin(V)

    fig.add_trace(
        go.Surface(
            x=xs,
            y=ys,
            z=zs,
            colorscale=[[0, "#059669"], [0.5, O_COLOR], [1, "#A7F3D0"]],
            showscale=False,
            hoverinfo="skip",
            lighting=dict(
                ambient=0.45,
                diffuse=0.85,
                specular=0.95,
                roughness=0.18,
                fresnel=0.5,
            ),
            lightposition=dict(x=1.5, y=-2.5, z=4.5),
        )
    )

def build_3d_board(board, win_cells, winner):
    fig = go.Figure()

    # Solid 3D base slab
    add_box(fig, -0.14, 3.14, -0.14, 3.14, -0.26, 0.0, BASE_COLOR, specular=0.4, roughness=0.5)

    win_set = set(win_cells)
    label_x, label_y, label_z, label_txt = [], [], [], []

    for r in range(3):
        for c in range(3):
            cx = c + 0.5
            cy = (2 - r) + 0.5
            val = board[r, c]

            if (r, c) in win_set:
                tile_color = WIN_X_TILE if winner == "X" else WIN_O_TILE
            else:
                tile_color = TILE_COLOR

            # Raised 3D cell tile
            add_box(
                fig,
                c + 0.06,
                c + 0.94,
                (2 - r) + 0.06,
                (2 - r) + 0.94,
                0.0,
                0.10,
                tile_color,
                specular=0.65,
                roughness=0.35,
            )

            if val == 1:
                add_3d_x(fig, cx, cy)
            elif val == -1:
                add_3d_o(fig, cx, cy)
            else:
                label_x.append(cx)
                label_y.append(cy)
                label_z.append(0.13)
                label_txt.append(str(r * 3 + c + 1))

    if label_txt:
        fig.add_trace(
            go.Scatter3d(
                x=label_x,
                y=label_y,
                z=label_z,
                mode="text",
                text=label_txt,
                textfont=dict(size=18, color=TEXT_COLOR, family="Arial Black"),
                hoverinfo="skip",
            )
        )

    fig.update_layout(
        height=520,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor=BG_COLOR,
        showlegend=False,
        hovermode=False,
        scene=dict(
            bgcolor=BG_COLOR,
            xaxis=dict(visible=False, range=[-0.25, 3.25]),
            yaxis=dict(visible=False, range=[-0.25, 3.25]),
            zaxis=dict(visible=False, range=[-0.4, 0.9]),
            aspectmode="data",
            camera=dict(
                eye=dict(x=0.0, y=-1.55, z=1.45),
                center=dict(x=0.0, y=0.0, z=-0.05),
            ),
        ),
    )
    return fig

# --- Initialize State ---
if "board" not in st.session_state:
    reset_game()
if "scores" not in st.session_state:
    st.session_state.scores = {"X": 0, "O": 0, "DRAW": 0}

# --- Header ---
st.title("🎮 3D Tic-Tac-Toe")
st.caption("Drag the 3D board with your cursor to rotate • Scroll to zoom")

left_col, right_col = st.columns([1.65, 1], gap="large")

# --- Left: Interactive 3D Board ---
with left_col:
    with st.container(border=True):
        fig = build_3d_board(
            st.session_state.board,
            st.session_state.win_cells,
            st.session_state.winner,
        )
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False},
        )

# --- Right: Scoreboard, Status & Move Pad ---
with right_col:
    with st.container(border=True):
        s1, s2, s3 = st.columns(3)
        s1.metric("❌ X", st.session_state.scores["X"])
        s2.metric("🤝 Draw", st.session_state.scores["DRAW"])
        s3.metric("⭕ O", st.session_state.scores["O"])

    if st.session_state.winner is None:
        turn_text = "❌ Player X's Turn" if st.session_state.current == 1 else "⭕ Player O's Turn"
        st.info(turn_text)
    elif st.session_state.winner == "DRAW":
        st.warning("🤝 It's a Draw! Start a new round.")
    else:
        icon = "❌" if st.session_state.winner == "X" else "⭕"
        st.success(f"🏆 {icon} Player {st.session_state.winner} Wins!")

    st.subheader("Pick a Tile (1–9)")
    with st.container(border=True):
        for r in range(3):
            cols = st.columns(3)
            for c in range(3):
                cell_num = r * 3 + c + 1
                val = st.session_state.board[r, c]
                label = "❌" if val == 1 else ("⭕" if val == -1 else str(cell_num))
                btn_type = "primary" if val != 0 else "secondary"

                with cols[c]:
                    if st.button(
                        label,
                        key=f"move_{r}_{c}",
                        use_container_width=True,
                        type=btn_type,
                        disabled=(val != 0 or st.session_state.winner is not None),
                    ):
                        st.session_state.board[r, c] = st.session_state.current
                        winner, win_cells = check_winner(st.session_state.board)

                        if winner is not None:
                            st.session_state.winner = winner
                            st.session_state.win_cells = win_cells
                            st.session_state.scores[winner] += 1
                            if winner != "DRAW":
                                st.balloons()
                        else:
                            st.session_state.current = -st.session_state.current

                        st.rerun()

    st.button("🔄 New Round", on_click=reset_game, use_container_width=True, type="primary")
    if st.button("🗑️ Reset Scores", use_container_width=True):
        st.session_state.scores = {"X": 0, "O": 0, "DRAW": 0}
        reset_game()
        st.rerun()