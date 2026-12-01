---
title: YNU Raytracing: How the Two-Step Formulas Are Deduced
heading: The YNU Raytrace: Where the Two Formulas Come From
deck: Deducing the two canonical steps — refraction $n'u' = nu - y\varphi$ and transfer $y' = y + u't'$ — from Snell's law and straight-line propagation
date: 2026-12-01
slug: ynu-raytracing
summary: The YNU paraxial raytrace reduces every optical system to two elementary moves — a refraction that changes the reduced angle nu = n·u by −yφ, and a transfer that changes the height by u′t′. This note derives both formulas from first principles and chains them surface by surface, ending with a two-lens worked example whose numbers close with the Gaussian reduction formula of the previous post.
lang: en
---

# The YNU Raytrace: Where the Two Formulas Come From

This is a supplement to the paraxial-raytracing material in John Greivenkamp's *Field Guide to Geometrical Optics* (SPIE Press), in the notation used by the University of Arizona OPTI 201/202 and OPTI 502 courses. It is the bookkeeping companion of the two earlier notes in this series: the refraction law used here is exactly the one derived in [*Optical Power and Focal Length*](optical-power.html), and the state vector $(y,\, nu)$ is the same one that the [*Gaussian Reduction*](gaussian-reduction.html) note multiplied as shear matrices — here the same two moves are executed step by step instead.

## 1. What the YNU raytrace is

"YNU" is the name of a bookkeeping scheme: the two letters stand for the two quantities that are tracked at every surface, **y** and **nu**:

- $y$ — the height of the ray above the optical axis;
- $nu = n\,u$ — the **reduced angle**: the ray's angle with the axis, $u$, multiplied by the refractive index $n$ of the space the ray is in.

Every paraxial ray is, at any plane, a column $\begin{pmatrix} y \\ nu \end{pmatrix}$. All of geometrical optics in the small-angle limit is then the following claim:

> a ray moves through an optical system in only two kinds of steps — **refract** at a surface (change $nu$), then **transfer** across the gap (change $y$) — and nothing else ever happens.

The two formulas of the whole method are

$$
\boxed{\;n'u' \;=\; nu - y\,\varphi\;} \qquad\text{(refraction)}
$$

$$
\boxed{\;y' \;=\; y + u'\,t'\;} \qquad\text{(transfer)}
$$

where $\varphi$ is the power of the surface and $t'$ the (signed) distance to the next surface. The rest of this note is a derivation of these two lines, and there will be nothing more to add after them: a "raytrace" is only the alternating application of the two.

## 2. State, signs, and the quantities in play

Light travels from left to right along the optical axis; angles are measured from the axis, positive counterclockwise (toward $+y$); heights above the axis are positive. All axial distances are signed along the ray direction.

| Symbol | Meaning |
|---|---|
| $y$ | Ray height above the axis (signed) |
| $u$ | Ray angle with the axis, in radians (signed); paraxially $u \approx \tan u$ |
| $n$ | Refractive index of the local space |
| $nu = n\,u$ | **Reduced angle**; the bookkeeping variable of the YNU scheme |
| $R$ | Radius of curvature of a surface (signed: $>0$ if the center of curvature lies to the right of the vertex) |
| $\varphi$ | Surface power, $\varphi = (n' - n)/R$ |
| $t'$ | Signed distance from the surface to the next one, along the ray |
| $y'$, $u'$, $n'$ | Height, angle, index in the space *after* the operation |

Why track $nu$ instead of the bare angle $u$? Because the custom of building lenses out of glass of different index makes Snell's law linear only in the product $n\sin u$; in the paraxial limit ($\sin u \to u$) this becomes the product $nu = n\,u$. Every move of the YNU scheme is a linear operation on $(y, nu)$, which is precisely what lets the whole trace be two straight lines of algebra per surface — and why Section 6 can be cross-checked against the shear matrices of the *Gaussian Reduction* note.

## 3. Step one — refraction: $n'u' = nu - y\varphi$

The refraction step is not a new law: it is the *single-surface* equation derived in the *Optical Power and Focal Length* note (there with the curvature written as $R$ and the power as $\Phi$). That derivation is short, so it is repeated here in the present notation, since the two formulas of the YNU method must both come from definite physics.

At a spherical surface of radius $R$ separating $n$ and $n'$, a ray strikes at height $y$. The surface normal at the hit point tilts from the axis by approximately

$$
\alpha \;\approx\; -\frac{y}{R},
$$

and the angles of incidence and refraction (relative to the normal) are therefore

$$
i = u - \alpha, \qquad i' = u' - \alpha.
$$

Snell's law in the paraxial limit, $n\,i = n'\,i'$, becomes

$$
n\,(u - \alpha) \;=\; n'\,(u' - \alpha),
$$

i.e.

$$
n'u' \;=\; nu + (n' - n)\,\alpha
\;=\; nu - (n' - n)\,\frac{y}{R}
\;=\; nu - y\;\underbrace{\frac{n' - n}{R}}_{\varphi}.
$$

So the two-line claim is exactly

$$
\boxed{\;n'u' \;=\; nu - y\,\varphi, \qquad \varphi \;=\; \frac{n' - n}{R}.\;}
$$

The content of the index step is a memory aid: the surface "kicks" the reduced angle by an amount proportional to the power and to the height at which the ray hits. Two special cases recur constantly:

- **No power** ($\varphi = 0$, a plane surface or a stop): refraction transmits the reduced angle unchanged, $n'u' = nu$ — only the geometric angle changes if the index does.
- **A 90° mirror face** ($n' = -n$, power $\varphi = -2n/R$): the same formula, with the sign convention that crossing a mirror flips the index sign; the YNU scheme never needs a separate rule for reflection.

For a thin lens treated as a single refracting step (the standard "surface per lens" shortcut), $\varphi$ is the lens power $\varphi = (n_l - 1)(1/R_1 - 1/R_2)$ computed from the two surface curvatures — or simply $1/f'$ in air.

## 4. Step two — transfer: $y' = y + u't'$

After the refraction at the current surface, the ray is in the space of index $n'$, carrying the reduced angle $n'u'$ computed by Section 3. Between the current surface and the next one there is no index change and no bending: the ray travels in a straight segment whose slope is the angle $u'$ it has after refraction.

Over a signed length $t'$, a line of slope $u'$ gains height

$$
\Delta y \;=\; u'\,t',
$$

which is the transfer formula:

$$
\boxed{\;y' \;=\; y + u'\,t'.\;}
$$

Two operational notes:

- The slope to use is the *post-refraction* angle $u' = (n'u')/n'$, i.e. the value produced by Section 3 divided by the local index. One can also write the transfer in reduced variables, $y' = y + \tau'\,(n'u')$ with the reduced thickness $\tau' = t'/n'$ — the same reduced-length bookkeeping that the *Gaussian Reduction* note calls $\tau$.
- During the transfer the reduced angle does **not** change: index and angle are both constant between surfaces. Hence $nu$ is continuous through every gap, and only the two special events (a surface, changing $nu$) are ever "events" in the trace.

![Both elementary moves at a single surface: refraction changes the reduced angle, transfer changes the height.](./images/ynu_refraction_transfer.svg)

**Figure 1.** The two elementary moves in one picture. A ray enters parallel to the axis ($u = 0$) at height $y = 2$. At the surface ($n = 1.00$, $n' = 1.50$, $R = +4$, so $\varphi = 0.125$) refraction changes the reduced angle from $nu = n\,u = 0$ to $n'u' = -y\varphi = -0.25$, i.e. $u' = -0.25/1.5 = -0.167$ — the ray is bent toward the axis. The transfer then carries it across the gap $t' = 8$ at that slope; the height gain $u't' = -1.33$ pulls the ray down to $y' = y + u't' = 0.76$ at the next surface (dashed plane). Angles, heights and the sagitta are exaggerated; not to scale. The two arrows under the labels are the two formulas in action: refraction subtracts $y\varphi$ from the reduced angle, transfer adds $u't'$ to the height.

## 5. The cycle: how a raytrace is organized

A raytrace is the alternation of Section 3 and Section 4, surface by surface:

1. At the current surface, take the incoming state $(y, nu)$ and the surface power $\varphi$.
2. **Refract**: $n'u' = nu - y\varphi$. (The height is unchanged by this step.)
3. **Transfer** across the next gap: $u' = (n'u')/n'$, then $y' = y + u't'$. (The reduced angle is unchanged by this step.)

Organized as a table (the standard YNU worksheet layout), one row per surface:

| surface | $y$ (in) | $nu$ (in) | $\varphi$ | $n'u' = nu - y\varphi$ | $u' = n'u'/n'$ | $t'$ | $y' = y + u't'$ |
|---|---|---|---|---|---|---|---|

Only two quantities ever need carrying: $y$ and $nu$. This is the entire technique. A few named rays then give the systematic answers:

- the **forward parallel ray**, started with $y_0 = 1$, $nu_0 = 0$, is the telescope of the whole system: where its exit ray crosses the axis is the rear focal point; minus the exit slope is the system power;
- the **backward parallel ray** ($y_N = 1$, $nu_N = 0$ from the image side) locates the front focal point;
- an **object ray** (started at the axial object point, $y_0 = 0$, $nu_0 = 0.1$) finds the image position and, together with the parallel ray, the magnification.

## 6. Worked example: two thin lenses, traced by hand

Two thin lenses in air: $f_1 = +100$, gap $t = 80$, $f_2 = +50$, all in millimeters. Trace the **forward parallel ray**, $y_1 = 1$, $nu_1 = 0$ (a bundle arriving from infinity).

| step | operation | result |
|---|---|---|
| lens 1 ($\varphi_1 = 1/100 = 0.01$) | refract | $n'u' = 0 - 1\cdot 0.01 = -0.01$, $u' = -0.01$ (air: $n'=1$) |
| gap 80 | transfer | $y_2 = 1 + (-0.01)(80) = 0.2$; $nu$ unchanged: $nu = -0.01$ |
| lens 2 ($\varphi_2 = 1/50 = 0.02$) | refract | $n'u' = -0.01 - (0.2)(0.02) = -0.014$, $u' = -0.014$ |

After lens 2 the ray is at height $y = 0.2$ with slope $u' = -0.014$. It crosses the axis a further

$$
\text{BFD} \;=\; -\frac{y}{u'} \;=\; \frac{0.2}{0.014} \;\approx\; 14.3\ \text{mm}
$$

beyond the second lens: the back focal distance.

The system behaves like a single lens whose power is the slope kick per unit input height of a parallel ray, $\Phi = 0.014$ (since $-u' = \Phi \cdot y_1 = \Phi \cdot 1$). Thus $f' = 1/\Phi = 71.4$ mm, and the rear principal plane of the equivalent system lies $f' - \text{BFD} = 71.4 - 14.3 = 57.1$ mm *before* lens 2, i.e. at $x = 22.9$ from lens 1 — a textbook case of a short (converging) optical train. The result closes with the earlier *Gaussian Reduction* formula,

$$
\Phi = \varphi_1 + \varphi_2 - \varphi_1\varphi_2\,\tau
= 0.01 + 0.02 - (0.01)(0.02)(80)
= 0.03 - 0.016 = 0.014,
$$

which is the same number obtained one surface at a time.

![The two-lens example traced by the YNU rules, and its equivalent single lens.](./images/ynu_worked_example.svg)

**Figure 2.** The worked example of Section 6. **(a)** The two thin lenses ($f_1 = +100$ at $x = 0$, gap $t = 80$, $f_2 = +50$ at $x = 80$, all mm). The forward parallel ray starts at $y_0 = 1$, $nu_0 = 0$: lens 1 kicks it to $u' = -0.01$; the transfer drops its height to $y_2 = 0.2$; lens 2 kicks it to $u' = -0.014$; and it crosses the axis at $x = 94.3$, that is BFD $= 14.3$ mm past $L_2$. **(b)** The equivalent single thin lens of power $\Phi = 0.014$, $f' = 71.4$, placed at the rear principal plane $P'$ ($x = 22.9$): the same parallel bundle is bent in one move to the same rear focal point $F'$. Vertical scale exaggerated by $35\times$ for legibility; not to scale.

## 7. The state-space picture, and why the scheme works

Because refraction changes only $nu$ and transfer changes only $y$, the whole trace is a staircase in the $(y, nu)$ plane: each surface is a **vertical** step $(\Delta nu = -y\varphi)$, each gap a **horizontal** step $(\Delta y = t'u')$. Figure 3 draws the Section 6 example as such a path.

![The Section 6 trace in (y, nu) state space.](./images/ynu_state_space.svg)

**Figure 3.** The example of Section 6 read in state space (abscissa $y$, ordinate $nu = n\,u$). The ray enters at $(1, 0)$, is kicked vertically by lens 1 to $(1, -0.01)$ — refraction moves only $nu$; moves horizontally to $(0.2, -0.01)$ — the transfer moves only $y$; is kicked vertically again to $(0.2, -0.014)$ by lens 2; and the dashed horizontal run on the bottom is the ray on its way to the axis: from height $0.2$ at slope $u' = -0.014$, the cross-axis distance is $\Delta y/|u'| = 14.3$ mm, the BFD. Refraction steps are red, transfer steps blue; grid lines mark $y = 1$, $y = 0.2$ and $nu = -0.01$.

This picture is also the source of the scheme's robustness checks:

- **Chained steps compose linearly.** Each move is a shear on $(y, nu)$. Multiplying the shears in order — transfer by transfer, surface by surface — yields the system matrix, and the $(2,1)$ entry of that product is the system power; this is exactly the *Gaussian Reduction* route, here reached by per-surface bookkeeping instead.
- **A zero-power gap or surface is a pure transfer** ($\Delta nu = 0$); a contacting pair ($t' = 0$) does not move $y$ and simply adds powers, $\Phi \to \varphi_1 + \varphi_2$.
- **The afocal limit.** If the exit parallel ray leaves with $u' = 0$ (as in §0's telescope), the trace still succeeds — the "rear focal point" simply never forms at finite distance, which the formula BFD $= -y/u'$ says correctly by diverging.

## 8. Sign checks and conventions

Two traps are worth naming, since the formulas punish sign errors instantly:

1. **$u'$ in the transfer is the post-refraction angle.** Forgetting to divide $n'u'$ by $n'$ before transferring (or writing the transfer in reduced form but then treating $\tau'$ as a bare length) is the classic way to get the height wrong in glass. In the $(y, nu)$ scheme the honest reduced thickness is $\tau' = t'/n'$; in the bare-slope form $y' = y + u't'$ it is the *geometric* slope $u'$ that is multiplied by the bare length $t'$.
2. **Signs ride along the ray direction.** $t'$ is signed along the propagation; a backward trace (for the front focal length) uses negative $t'$, and crossing a mirror flips the index, $n' = -n$. The formulas never branch; they only ask that the inputs be signed consistently.

## References

1. Greivenkamp, J. E. *Field Guide to Geometrical Optics* (Vol. 1). SPIE Press, 2004: 12–13. — the refraction and transfer equations of the paraxial raytrace summarized here.
2. Greivenkamp, J. E. *Paraxial Raytracing*. OPTI-201/202 Geometrical and Instrumental Optics, College of Optical Sciences, University of Arizona. — the YNU/state-vector organization of the raytrace and its use for Gaussian properties.
3. Greivenkamp, J. E. *Gaussian Reduction*. OPTI-502 Optical Design and Instrumentation I, College of Optical Sciences, University of Arizona. — the shear-matrix view of the same two moves, cross-checked here in Section 6.
4. "YNU Ray Trace Worksheet". *Optics: The Website* — interactive implementation of the same convention, used here to validate the notation of Section 2.