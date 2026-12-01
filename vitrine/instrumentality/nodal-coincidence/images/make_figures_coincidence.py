# -*- coding: utf-8 -*-
"""生成《节点与主平面的重合：两个角度的证明》的示意图（仅 SVG）。

Figure 1 (nodal_coincidence.svg)：两个面板对比——
(a) 两侧介质相同（n = n'）时节点与主平面重合：N = P、N' = P'，
    绿色实线为同时穿过两节点的光线，出射光线平行于入射光线（alpha = alpha'）；
(b) 两侧介质不同（n != n'）时节点相对主平面整体平移：
    位移 z_PN = z'_PN = (n' - n) f_E != 0。

Figure 2 (focal_lengths_nodal.svg)：角度二的焦距对称性示意——
n = n' 时 f' = -f，前焦点 F、主点 P（= 节点 N）与后焦点 F'、主点 P'（= 节点 N'）
的距离关系完全对称。
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Arc, PathPatch
from matplotlib.path import Path

cjk_candidates = ["PingFang SC", "Hiragino Sans GB", "Heiti SC", "Songti SC",
                  "Arial Unicode MS", "STHeiti", "STSong", "Noto Sans CJK SC"]
installed = {nf.name for nf in font_manager.fontManager.ttflist}
chosen = [c for c in cjk_candidates if c in installed] or ["DejaVu Sans"]
plt.rcParams["font.family"] = chosen + ["sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

BLUE = "#1f6fb2"
GREEN = "#2e7d32"
RED = "#c0392b"
INK = "#20364d"
GRAY = "#555555"
GRAY2 = "#8a8f98"

# ---------------- 公共元素 ----------------

def draw_lens(ax, xc_l=1.7, xc_r=4.3, yt=2.55):
    verts = [(xc_l, -yt), (xc_l - 0.75, 0.0), (xc_l, yt), (xc_l, yt),
             (xc_r, yt), (xc_r + 0.75, 0.0), (xc_r, -yt), (xc_r, -yt)]
    codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3, Path.CURVE3,
             Path.LINETO, Path.CURVE3, Path.CURVE3, Path.CURVE3]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor="#eef2f7",
                           edgecolor=INK, lw=1.6, zorder=1))


def draw_axis(ax, x0, x1, y=0.0, label=True):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="-|>", lw=1.0, color="0.4",
                                ls=(0, (6, 3))))
    if label:
        ax.text(x0 - 0.15, y - 0.42, "光轴", fontsize=10, color=GRAY2,
                ha="right")


def draw_planes(ax, xP, xPp, ylim=2.35, lab_y=3.35):
    for x, lab in ((xP, r"$P$"), (xPp, r"$P'$")):
        ax.plot([x, x], [-ylim, ylim], color=GRAY2, lw=1.1,
                ls=(0, (5, 3)), zorder=2)
        ax.text(x, lab_y, lab, fontsize=14, ha="center", color="0.15")


def draw_node_dots(ax, xs):
    for x in xs:
        ax.plot([x], [0], marker="o", ms=8, mfc=RED, mec="none", zorder=5)


def draw_nodal_ray(ax, xN, xNp, m=0.4, x_pad=4.7, end_pad=5.25):
    xs = xN - x_pad
    xe = xNp + end_pad
    xV = (xN + xNp) / 2.0
    yV = -m * (xV - xN)
    pts = [(xs, -m * (xs - xN)), (xN, 0.0), (xV, yV), (xNp, 0.0),
           (xe, m * (xe - xNp))]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=GREEN, lw=2.2,
            solid_capstyle="round", zorder=3)
    ax.plot([xs + 1.0], [-m * (xs + 1.0 - xN)], marker=">", ms=11,
            color=GREEN, zorder=4)
    ax.plot([xNp + 1.2], [m * 1.2], marker=">", ms=11, color=GREEN, zorder=4)


def draw_angles(ax, xN, xNp, m=0.4):
    ang = 21.8                 # arctan(m) 度
    ax.add_patch(Arc((xN, 0), width=0.7, height=0.7, theta1=-ang, theta2=0,
                     color=GREEN, lw=1.4, zorder=4))
    ax.text(xN + 0.55, -0.22, r"$\alpha$", fontsize=13, color=GREEN)
    ax.add_patch(Arc((xNp, 0), width=0.7, height=0.7, theta1=0, theta2=ang,
                     color=GREEN, lw=1.4, zorder=4))
    ax.text(xNp + 0.55, 0.10, r"$\alpha'$", fontsize=13, color=GREEN)


def add_media_labels(ax, xP, xPp):
    ax.text(0.75, 2.15, r"$n$", fontsize=12, ha="center", color=GRAY)
    ax.text(xPp + 0.9, 2.15, r"$n'$", fontsize=12, ha="center", color=GRAY)


# ---------------- Figure 1 ----------------

fig, (axa, axb) = plt.subplots(1, 2, figsize=(17.2, 6.9))
for a in (axa, axb):
    a.set_xlim(-5.5, 12.6)
    a.set_ylim(-3.45, 3.85)
    a.axis("off")
    a.set_aspect("equal")
    draw_axis(a, -5.2, 12.2)
    draw_lens(a)
    draw_planes(a, 0.0, 5.0)
    add_media_labels(a, 0.0, 5.0)

# --- 面板 (a)：n = n'，节点与主平面重合 ---
draw_nodal_ray(axa, 0.0, 5.0)
draw_node_dots(axa, (0.0, 5.0))
draw_angles(axa, 0.0, 5.0)
axa.text(0.0, -1.15, r"$N = P$", fontsize=13, ha="center", color=RED)
axa.text(5.0, -1.15, r"$N' = P'$", fontsize=13, ha="center", color=RED)
axa.text(-4.6, 3.45, "绿色实线：穿过 N 与 N' 的光线（出射平行于入射）",
         fontsize=10.5, color=GRAY, va="center")
axa.text(3.0, -2.7, r"$n = n' \;\Rightarrow\; z_{PN} = z'_{PN} = 0$",
         fontsize=14, color=RED, ha="center")
axa.set_title(r"$n = n'$（两侧介质相同，如透镜置于空气）", fontsize=12.5)

# --- 面板 (b)：n != n'，节点整体平移 ---
xN, xNp = 1.9, 6.9
draw_nodal_ray(axb, xN, xNp)
draw_node_dots(axb, (xN, xNp))
draw_angles(axb, xN, xNp)
axb.text(xN, -1.1, r"$N$", fontsize=13, ha="center")
axb.text(xNp, -1.1, r"$N'$", fontsize=13, ha="center")
axb.annotate("", xy=(0.0, -0.35), xytext=(xN, -0.35),
             arrowprops=dict(arrowstyle="<->", lw=1.5, color="#4a4a4a"))
axb.text((0.0 + xN) / 2, -0.85, r"$z_{PN}$", fontsize=12.5, ha="center",
         color="#4a4a4a")
axb.annotate("", xy=(5.0, 0.35), xytext=(xNp, 0.35),
             arrowprops=dict(arrowstyle="<->", lw=1.5, color="#4a4a4a"))
axb.text((5.0 + xNp) / 2, 0.85, r"$z'_{PN}$", fontsize=12.5, ha="center",
         color="#4a4a4a")
axb.text(-4.6, 3.45, "绿色实线：穿过 N 与 N' 的光线（出射平行于入射）",
         fontsize=10.5, color=GRAY, va="center")
axb.text(3.0, -2.7, r"$n \neq n' \;\Rightarrow\; z_{PN} = z'_{PN} = (n'-n)\,f_E \neq 0$",
         fontsize=13.5, color=RED, ha="center")
axb.set_title(r"$n \neq n'$（两侧介质不同，如物方浸液）", fontsize=12.5)

fig.tight_layout(w_pad=2.5)
fig.savefig("nodal_coincidence.svg", bbox_inches="tight", facecolor="white")
print("written: nodal_coincidence.svg")

# ---------------- Figure 2 ----------------

fig2, ax2 = plt.subplots(figsize=(12.6, 5.4))
ax2.set_xlim(-6.7, 11.5)
ax2.set_ylim(-3.2, 3.5)
ax2.axis("off")
ax2.set_aspect("equal")
draw_axis(ax2, -6.4, 11.1)
draw_lens(ax2)

xP, xPp = 0.0, 5.0
f_abs = 2.5
xF, xFp = xP - f_abs, xPp + f_abs      # 前焦点 F = -2.5，后焦点 F' = 7.5

# 焦点平面（较短虚线）
for x, lab, yy in ((xF, r"$F$", 1.75), (xFp, r"$F'$", 1.75)):
    ax2.plot([x, x], [-1.7, 1.7], color=GRAY2, lw=1.0, ls=(0, (4, 3)), zorder=2)
    ax2.text(x, yy, lab, fontsize=14, ha="center", color="0.15")

# 主平面
for x, lab, yy in ((xP, r"$P$", 2.6), (xPp, r"$P'$", 2.6)):
    ax2.plot([x, x], [-2.3, 2.3], color=GRAY2, lw=1.1, ls=(0, (5, 3)), zorder=2)
    ax2.text(x, yy, lab, fontsize=14, ha="center", color="0.15")

# 节点（与主点重合）
draw_node_dots(ax2, (0.0, 5.0))
ax2.text(0.0, -1.05, r"$N = P$", fontsize=13, ha="center", color=RED)
ax2.text(5.0, -1.05, r"$N' = P'$", fontsize=13, ha="center", color=RED)

# 焦距箭头：|f|（F -> P）与 |f'|（P' -> F'）
ax2.annotate("", xy=(xF, -0.35), xytext=(xP, -0.35),
             arrowprops=dict(arrowstyle="<->", lw=1.5, color=BLUE))
ax2.text((xF + xP) / 2, -0.9, r"$|f|$", fontsize=13, ha="center", color=BLUE)
ax2.annotate("", xy=(xPp, 0.35), xytext=(xFp, 0.35),
             arrowprops=dict(arrowstyle="<->", lw=1.5, color=BLUE))
ax2.text((xPp + xFp) / 2, 0.85, r"$|f'|$", fontsize=13, ha="center", color=BLUE)

ax2.text(-6.0, 3.1, "节点到焦点的距离等于焦距",
         fontsize=11, color=GRAY, va="center")
ax2.text(2.0, -2.75,
         r"$f'/f = -n'/n$，$n = n' \Rightarrow f' = -f \Rightarrow N = P,\ N' = P'$",
         fontsize=14.5, color=RED, ha="center")

fig2.tight_layout()
fig2.savefig("focal_lengths_nodal.svg", bbox_inches="tight", facecolor="white")
print("written: focal_lengths_nodal.svg")