#!/usr/bin/env python3
"""Figures for the YNU-raytracing post.

Figure 1: one refraction + one transfer at a single spherical surface
          (n=1.00 -> n'=1.50, R=+4, phi=0.125): ray enters parallel at y=2,
          leaves with u' = -phi*y/n' = -0.167, transfers t'=8 to the next
          surface at y' = y + u't' = 0.76.
Figure 2: the same trace in (y, nu) state space -- refraction moves the
          state vertically (nu changes, y fixed), transfer moves it
          horizontally (y changes, nu fixed). Two thin lenses in air,
          f1=+100, gap 80, f2=+50  (example of Figure 3):
            (1,   0)   --refr1--> (1,   -0.01)
            (1,  -0.01) --xf1----> (0.2, -0.01)
            (0.2, -0.01) --refr2--> (0.2, -0.014)
            (0.2, -0.014) --to F'-> (0, -0.014)   [BFD = 0.2/0.014 = 14.3 mm]
Figure 3: worked example, two thin lenses in air: L1 f=+100 at x=0, gap t=80,
          L2 f=+50 at x=80. Forward parallel ray y0=1, nu0=0:
            y1=1, nu1'=-0.01; y2=0.2, nu2'=-0.014;
            system phi = 0.014, f'=71.4 (from equivalent single lens),
            rear principal plane P' at x=22.9, BFD = 14.3 beyond L2, F' at 94.3.
          (a) the two-lens system traced;  (b) the equivalent single thin lens.

Run:  python3 images/make_figures_ynu.py
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

plt.rcParams.update({
    "font.family": "STIXGeneral",
    "mathtext.fontset": "stix",
    "font.size": 12,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})

INK, GRAY, DIM = "#1d1d1f", "#5f6368", "#8a8f98"
SURF, BLUE, RED, TEAL = "#1f3b57", "#1f6feb", "#c0392b", "#0f7b6c"


def head(ax, p, d, color, ms=13, z=6):
    p = np.asarray(p, float)
    d = np.asarray(d, float) / np.linalg.norm(d)
    ax.annotate("", xy=p + 0.30 * d, xytext=p - 0.30 * d,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=0,
                                mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)


def ray(ax, p0, p1, color, lw=2.0, head_frac=0.55, z=4, ls="-"):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=lw, zorder=z,
            solid_capstyle="round", linestyle=ls)
    head(ax, p0 + head_frac * (p1 - p0), p1 - p0, color)


def dim(ax, x0, x1, y, label, ylab, color=DIM, fs=11.5, lw=0.9, tick=0.14, tc="#3c4043"):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=8), zorder=2)
    for x in (x0, x1):
        ax.plot([x, x], [y - tick, y + tick], color=color, lw=0.8, zorder=2)
    ax.text((x0 + x1) / 2, ylab, label, ha="center", va="center",
            fontsize=fs, color=tc)


# =========================================================================
# Figure 1 -- the two elementary moves at one surface
# =========================================================================
def figure1(path_svg):
    R1, n, n2 = 4.0, 1.00, 1.50
    phi = (n2 - n) / R1                  # 0.125
    y_in = 2.0
    u_out = -phi * y_in / n2             # -0.1667 rad
    t_next = 8.0
    sx = R1 - np.sqrt(R1 ** 2 - y_in ** 2)   # x of hit point P
    y_out = y_in + u_out * (t_next - sx)      # 0.67

    fig, ax = plt.subplots(figsize=(11.6, 5.4))
    ax.set_xlim(-2.6, 11.8)
    ax.set_ylim(-1.9, 3.75)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-2.5, 10.7], [0, 0], color=DIM, lw=1.0, zorder=1)
    ax.text(-2.62, -0.33, "axis", fontsize=10, color=DIM, ha="left", va="center")

    # surface (bulging right) through the vertex V=(0,0), center C=(R1,0)
    tt = np.radians(np.linspace(-26.0, 32.0, 300))
    ax.plot(R1 - R1 * np.cos(tt), R1 * np.sin(tt), color=SURF, lw=3.4, zorder=5,
            solid_capstyle="round")
    # normal through the hit point (the radius)
    P = np.array([sx, y_in])
    d = np.array([R1 - sx, -y_in]) 
    d = d / np.linalg.norm(d)
    n_top = P + 1.75 * d
    ax.plot([n_top[0], P[0]], [n_top[1], P[1]], color=GRAY, lw=1.1,
            ls=(0, (5, 3)), zorder=2)
    ax.plot([R1, R1], [0, 0], "o", ms=4, color=GRAY, zorder=2)
    ax.text(R1 + 0.10, -0.30, r"$C$", fontsize=12, color=INK, ha="left", va="center")

    # incident ray: parallel (u=0) at height y_in
    ray(ax, (-2.5, y_in), P, BLUE, lw=2.3, head_frac=0.75)
    # refracted ray
    P2 = np.array([t_next, y_out])
    ray(ax, P, P2, RED, lw=2.3, head_frac=0.6)
    # continuation past the next surface (dashed)
    ray(ax, P2, (11.4, y_out + u_out * (11.4 - t_next)), RED, lw=1.4,
        head_frac=0.5, ls=(0, (6, 4)), z=3)

    # dashed plane of the next surface
    ax.plot([t_next, t_next], [-0.9, 1.6], color=DIM, lw=1.1, ls=(0, (3, 3)), zorder=1)
    ax.plot([t_next, t_next], [y_out, y_out - 0.09], color="#3c4043", lw=0.9, zorder=1)
    ax.text(t_next + 0.35, 1.35, "next surface", fontsize=11, color=DIM,
            ha="left", va="center")

    # height markings
    ax.plot([-0.14, sx], [y_in, y_in], color=DIM, lw=0.9, ls=(0, (2, 2)), zorder=1)
    # vertical double-headed bracket for y, left of the entrance ray
    ax.annotate("", xy=(-1.75, y_in), xytext=(-1.75, 0.0),
                arrowprops=dict(arrowstyle="<|-|>", color=DIM, lw=0.9,
                                shrinkA=0, shrinkB=0, mutation_scale=8), zorder=2)
    for yt in (0.0, y_in):
        ax.plot([-1.75, -1.62], [yt, yt], color=DIM, lw=0.8, zorder=2)
    ax.text(-1.98, y_in / 2, r"$y=2$", fontsize=12, color="#3c4043",
            ha="center", va="center")

    ax.text(sx + 0.45, y_in + 0.32, r"$P$", fontsize=13, color=INK, ha="left", va="center")
    ax.text(-2.45, 3.26, r"$n=1.00$  (air)", fontsize=13, color=INK, ha="left", va="center")
    ax.text(7.6, 3.26, r"$n'=1.50$  (glass)", fontsize=13, color=INK, ha="left", va="center")

    # labels along the refracted ray
    ax.text(3.6, 1.30, r"$u'=-0.167$", fontsize=12.5, color=RED, ha="center", va="center")
    ax.text(-0.9, 1.30, r"$u=0$ (parallel)", fontsize=12.5, color=BLUE, ha="center", va="center")
    y_out_label = f"$y'=y+u't'={y_out:.2f}$"
    ax.text(8.85, 0.40, y_out_label, fontsize=12.5, color=RED,
            ha="center", va="bottom")
    dim(ax, 0, t_next, -0.82, r"$t'=8$", -1.32)
    ax.text(4.1, 2.85, r"refraction:  $\Delta(nu)=-y\,\phi=-0.25$",
            fontsize=12, color=INK, ha="center", va="center")

    ax.text(-2.45, 3.56, r"$\phi=(n'-n)/R=+0.125$", fontsize=12.5, color=SURF,
            ha="left", va="center")

    ax.plot(P[0], P[1], "o", ms=7, color=INK, mec="white", mew=1.4, zorder=9)
    ax.plot(t_next, y_out, "o", ms=7, color=RED, mec="white", mew=1.4, zorder=9)

    fig.savefig(path_svg, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print(f"wrote {path_svg}")


# =========================================================================
# Figure 2 -- the trace in (y, nu) state space
# =========================================================================
def figure2(path_svg):
    ph1, ph2 = 0.01, 0.02
    y0, nu0 = 1.0, 0.0
    nu1 = nu0 - y0 * ph1                       # -0.01
    y1 = y0 + nu1 * 80.0                       # 0.2         (air: nu = u, t=80)
    nu2 = nu1 - y1 * ph2                       # -0.014
    y2 = 0.0                                    # to the axis (F')

    fig, ax = plt.subplots(figsize=(10.6, 6.4))
    ax.set_xlim(-0.12, 1.30)
    ax.set_ylim(-0.017, 0.0048)
    ax.axis("off")

    # axes
    ax.annotate("", xy=(1.34, 0), xytext=(-0.16, 0),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2,
                                mutation_scale=12, shrinkA=0, shrinkB=0), zorder=6)
    ax.annotate("", xy=(0, 0.0048), xytext=(0, -0.019),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2,
                                mutation_scale=12, shrinkA=0, shrinkB=0), zorder=6)
    ax.text(1.36, 0.0004, r"$y$", fontsize=14, color=INK, ha="left", va="center")
    ax.text(0.03, 0.0045, r"$\nu\;=\;n\,u$", fontsize=14, color=INK, ha="left", va="center")
    ax.text(-0.06, 0.0004, r"$0$", fontsize=10.5, color=DIM, ha="right", va="center")

    # grid of constant-nu / constant-y reference lines
    for yi in (0.2, 0.5, 1.0):
        ax.plot([yi, yi], [-0.017, 0.0036], color="#e8eaed", lw=0.8, zorder=1)
    for nui in (-0.01, -0.014, -0.005):
        ax.plot([-0.06, 1.3], [nui, nui], color="#e8eaed", lw=0.8, zorder=1)
    ax.text(1.03, 0.0031, r"$y=1$", fontsize=10, color=DIM, ha="center", va="center")
    ax.text(0.00, -0.0052, r"$\nu=-0.01$", fontsize=10, color=DIM, ha="center", va="center")

    # the staircase
    A = np.array([1.0, 0.0])
    B = np.array([1.0, nu1])
    C = np.array([y1, nu1])
    D = np.array([y1, nu2])
    E = np.array([y2, nu2])                     # on the y=0 line: the axis

    # transfer 1 & the run to F' are horizontal, in blue (dashed going to F')
    ray(ax, A, B, RED, lw=2.6, head_frac=0.5)
    ray(ax, B, C, BLUE, lw=2.6, head_frac=0.5)
    ray(ax, C, D, RED, lw=2.6, head_frac=0.5)
    ray(ax, D, E, TEAL, lw=2.4, head_frac=0.55, ls=(0, (6, 3)), z=5)

    for p in (A, B, C, D, E):
        ax.plot(p[0], p[1], "o", ms=6.5, color=INK, mec="white", mew=1.3, zorder=9)

    # labels at each vertex
    ax.text(A[0] + 0.05, A[1] + 0.0007, r"enter $y=1,\ \nu=0$", fontsize=11.5,
            color=INK, ha="left", va="center")
    ax.text(B[0] + 0.05, B[1] - 0.0012, r"lens 1:  $\nu$ drops by  $y\phi_1=0.01$",
            fontsize=11.5, color=RED, ha="left", va="center")
    ax.text(C[0] - 0.05, C[1] - 0.0013, r"transfer:  $y$ drops to  $0.2$",
            fontsize=11.5, color=BLUE, ha="right", va="center")
    ax.text(D[0] + 0.05, D[1] + 0.0006, r"lens 2:  drops by  $y_2\phi_2=0.004$",
            fontsize=11.5, color=RED, ha="left", va="center")
    ax.text(E[0] + 0.14, E[1] - 0.0010,
            r"run to $\,y=0$:  $\Delta y = 0.2$" + "\n" +
            r"$\Rightarrow$ BFD $=0.2/0.014 \approx 14.3$ mm",
            fontsize=11.5, color=TEAL, ha="left", va="center")

    ax.text(1.06, -0.0162,
            r"refraction: $\Delta\nu=-y\phi$  (vertical)     "
            r"transfer:  $\Delta y=t'\,u'$  (horizontal)",
            fontsize=12.5, color=INK, ha="left", va="center")

    fig.savefig(path_svg, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print(f"wrote {path_svg}")


# =========================================================================
# Figure 3 -- worked example: two thin lenses (a) and equivalent lens (b)
# =========================================================================
def figure3(path_svg):
    f1, gap, f2 = 100.0, 80.0, 50.0
    ph1, ph2 = 1 / f1, 1 / f2
    y1, nu1 = 1.0, -ph1                       # after L1
    y2, nu2 = y1 + nu1 * gap, nu1              # at L2
    nu_exit = nu2 - y2 * ph2                   # -0.014
    phi_sys = -nu_exit                         # system power
    fp = 1.0 / phi_sys                         # 71.4
    bfd = -y2 / nu_exit                        # 14.3  (beyond L2)
    xP = gap - (fp - bfd)                      # rear principal plane position
    xF = xP + fp                               # rear focal point
    SC = 35.0                                  # height scale for drawing

    fig, (axa, axb) = plt.subplots(1, 2, figsize=(14.4, 5.4), gridspec_kw={"wspace": 0.16})
    for ax in (axa, axb):
        ax.set_xlim(-14, 116)
        ax.set_ylim(-42, 66)
        ax.axis("off")
        ax.plot([-13, 115], [0, 0], color=DIM, lw=1.0, zorder=1)

    def thin_lens(ax, x, fval, color=SURF, h=40, label=""):
        ax.plot([x, x], [-h, h], color=color, lw=2.6, zorder=4)
        ax.plot([x - 6, x + 6], [h - 8, h], color=color, lw=1.5, zorder=4)
        ax.plot([x - 6, x + 6], [-h + 8, -h], color=color, lw=1.5, zorder=4)
        if fval > 0:                              # convex: both sides bulge out
            ax.plot([x + 4, x + 10], [0, 0], color=color, lw=1.5, zorder=4)
        else:
            ax.plot([x - 10, x - 4], [0, 0], color=color, lw=1.5, zorder=4)
        ax.text(x, -h - 9, label, fontsize=12, color=INK, ha="center", va="center")

    # ---------------- panel (a): two-lens trace ----------------
    thin_lens(axa, 0, f1, label=rf"$f_1=+100$")
    thin_lens(axa, gap, f2, label=rf"$f_2=+50$")
    axa.text(-13.5, 62, "(a)", fontsize=13, color="#9aa0a6", ha="left", va="center",
             weight="bold")

    P0 = np.array([-13.5, y1 * SC])
    P1 = np.array([0.0, y1 * SC])
    P2 = np.array([gap, y2 * SC])
    P3 = np.array([xF, 0.0])
    ray(axa, P0, P1, BLUE, lw=2.2, head_frac=0.8)
    ray(axa, P1, P2, TEAL, lw=2.6, head_frac=0.45)
    ray(axa, P2, P3, RED, lw=2.6, head_frac=0.5)
    # dashed continuation past F'
    ray(axa, P3, (116, (116 - xF) * nu_exit), RED,
        lw=1.3, ls=(0, (6, 4)), z=3)

    axa.plot([0, 0], [y2*SC, y1*SC], color="#e8eaed", lw=0.8, ls=(0, (3, 3)), zorder=1)
    axa.plot(xF, 0, "o", ms=8, mfc="white", mec=INK, mew=1.6, zorder=9)
    axa.text(xF, -8.5, r"$F'$", fontsize=13, color=INK, ha="center", va="center")

    axa.text(-13.5, 8, r"parallel bundle" + "\n" + r"$y_0=1,\ \nu_0=0$",
             fontsize=11.5, color=BLUE, ha="left", va="center")
    dim(axa, gap, xF, -34, r"BFD $=14.3$", -41)
    dim(axa, 0, gap, -34, r"$t=80$", -41)
    axa.text(gap / 2, y2 * SC + 8, rf"$y_2=0.2$", fontsize=12, color=TEAL,
             ha="center", va="center")

    # ---------------- panel (b): equivalent single lens ----------------
    thin_lens(axb, xP, fp, color=TEAL, label=rf"$\Phi=0.014,\ f'=71.4$")
    axb.text(-13.5, 62, "(b)", fontsize=13, color="#9aa0a6", ha="left", va="center",
             weight="bold")

    Q0 = np.array([-13.5, y1 * SC])
    Q1 = np.array([xP, y1 * SC])
    Q2 = np.array([xF, 0.0])
    ray(axb, Q0, Q1, BLUE, lw=2.2, head_frac=0.8)
    ray(axb, Q1, Q2, RED, lw=2.6, head_frac=0.5)
    axb.plot(xF, 0, "o", ms=8, mfc="white", mec=INK, mew=1.6, zorder=9)
    axb.text(xF, -8.5, r"$F'$", fontsize=13, color=INK, ha="center", va="center")

    dim(axb, xP, xF, -34, rf"$f'={fp:.1f}$", -41)
    axb.text(xP + 5, 0 - 8, r"$P'$", fontsize=13, color=INK, ha="left", va="center")
    axb.text(-13.5, 8, r"same parallel bundle" + "\n" + r"$y_0=1,\ \nu_0=0$",
             fontsize=11.5, color=BLUE, ha="left", va="center")

    fig.savefig(path_svg, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print(f"wrote {path_svg}")


if __name__ == "__main__":
    figure1("images/ynu_refraction_transfer.svg")
    figure2("images/ynu_state_space.svg")
    figure3("images/ynu_worked_example.svg")
    print("done")