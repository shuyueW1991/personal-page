---
title: Gaussian Reduction of a Two-Component System
heading: Gaussian Reduction: How a Pair of Components Becomes One
deck: Deriving system power φ = φ₁ + φ₂ − φ₁φ₂τ and the principal-plane shifts d, d′
date: 2026-11-20
slug: gaussian-reduction
summary: Gaussian reduction collapses a pair of optical components into one equivalent focal system. This note derives the system power φ = φ₁ + φ₂ − φ₁φ₂τ from ray transfer and shows how the principal-plane shifts d, d′ follow from the same matrix, with a physical reading of the cross term.
lang: en
---

# Gaussian Reduction: How a Pair of Components Becomes One

This is a supplement to the Gaussian-reduction material in John Greivenkamp's *Field Guide to Geometrical Optics* (SPIE Press) on combining two optical components into a single equivalent focal system. The discussion below reconstructs the reasoning from scratch—a paraxial ray is tracked through two components one step at a time—so no figure is reproduced or required.

## 1. What Gaussian reduction is

Gaussian reduction is the process of combining several optical components, two at a time, into one **equivalent focal system**: a single power φ wearing two principal planes, P and P′, placed so that the reduced system bends light exactly as the original chain does. The benefit is that everything one ever wants to compute—focal lengths, image positions, magnifications, back focal distance—can then be read off the one equivalent system, and the interior construction is forgotten.

Two components are the atomic step: every multi-component system is reduced by repeatedly applying the two-component rule, peeling the chain into fewer and fewer components until a single equivalent system remains. Getting this one step right is therefore the whole method.

## 2. The two-component system and its numbers

Each component *i* is thin, meaning its bending happens in a plane: the front (object-side) principal plane Pᵢ and the rear (image-side) principal plane Pᵢ′ (for a thin lens these coincide). Light travels left to right.

| Symbol | Meaning |
|---|---|
| φ₁, φ₂ | Powers of the first and second component |
| t | **Directed** distance in the intermediate space, from P₁′ to P₂ |
| n₂ | Refractive index of the intermediate space (between the components) |
| τ = t/n₂ | **Reduced** thickness of the intermediate space |
| n, n′ | Refractive index of the object space and of the image space |
| P, P′ | Front, rear principal plane of the equivalent system |
| d | Shift of P from P₁, measured in object space (positive: along the ray direction) |
| d′ | Shift of P′ from P₂′, measured in image space (positive: along the ray direction) |

The intermediate quantity τ, not the physical length t, is what enters every formula. That is not a stylistic choice: in the paraxial skeleton of optics any drift in ray height is proportional to the *optical* length t/n, and mixing bare lengths and indices is precisely how sign and scale errors creep in (Section 6 returns to this).

### 2.1 Principal planes: which P is which

**The subscript is the whole story.** $P_1$, $P_1'$, $P_2$, $P_2'$ belong to the two *original components*; $P$, $P'$ (no subscript) belong to the *equivalent system* produced by the reduction. Both pairs mean the same thing—front (object-side) and rear (image-side) principal plane—only the system differs.

Every optical component, however complicated, bends light *as if* the incoming rays entered at one plane and the outgoing rays left at another. These two planes are its principal planes: the front principal plane $P_i$, from which the object distance of component $i$ is measured, and the rear principal plane $P_i'$, from which its image distance is measured. (Their defining property: they are conjugate planes of unit, erect transverse magnification—a segment lying exactly in $P_i$ is imaged into $P_i'$ with the same height and orientation.) For a **thin** component the bending happens in a single plane, so the two coincide, $P_1 = P_1'$ and $P_2 = P_2'$; in Figure 1 each component is therefore one black line. For a real thick lens they are generally distinct planes separated by the lens thickness, but that gap is *inside* the component and invisible to the outside.

The gap between components, t, is always measured between principal planes—from the first component's rear plane $P_1'$ to the second component's front plane $P_2$—so its definition survives even when the components are thick; for thin ones it is simply the lens-to-lens spacing.

After the reduction there is again a system with two principal planes, $P$ and $P'$, and they are generally **separated**, because the equivalent system has swallowed the interior gap t: the reduction cannot make that distance vanish, it can only push it out of the ray path and encode it in the positions of the two planes. The shifts $d$ and $d'$ say where: $P$ lies a directed distance $d$ after $P_1$, and $P'$ a directed distance $d'$ from $P_2'$ (negative: before it). The two planes can end up almost anywhere—inside the system between the components, or crossed in either order, as in Figure 1 where $P'$ sits *before* $P$. What is fixed is that the reduced system reproduces the ray transfer of the original (Section 4), so any ray that the pair of components would bend in two steps is bent in one step by the equivalent system instead.

| Quantity | Result |
|---|---|
| System power | φ = φ₁ + φ₂ − φ₁φ₂τ |
| Front plane shift | d/n = (φ₂/φ) τ, i.e. d = (n/n₂)(φ₂/φ) t |
| Rear plane shift | d′/n′ = −(φ₁/φ) τ, i.e. d′ = −(n′/n₂)(φ₁/φ) t |
| Rear focal length | f_R′ = n′/φ |
| Back focal distance | BFD = f_R′ + d′ |

The rest of this note is a derivation of the first row—the reduction formula—and of the two shifts, using nothing but the two elementary steps of paraxial ray transfer.

![Two-component system and its equivalent reduction.](./images/gaussian_reduction.svg)

**Figure 1.** The two-component system (black) collapsed into an equivalent system (green). Each black line is one thin component, whose two principal planes therefore coincide, P₁ = P₁′ and P₂ = P₂′ (subscripts label the original components; plain P and P′ label the equivalent system—§2.1); t is the directed gap between them. The green planes P and P′ are the front and rear principal planes of the equivalent system, shifted by d from P₁ and by d′ from P₂′ respectively—for separated converging components they can sit inside the system, with P′ *before* P (as drawn, not to scale). A parallel ray enters at height y₁, is bent by the first component, reaches the second component at the reduced height y₂ < y₁, and crosses the axis at F′, the rear focal point of the equivalent system. The dashed green path is the same ray for the reduced system: straight at height y₁ up to P, bent there once, and arriving at the same F′. Because both the solid and dashed rays end at F′, the two systems are indistinguishable as far as a parallel bundle is concerned.

## 3. The machinery: two shear moves

A ray is a state vector

$$
\mathbf{x} = \begin{pmatrix} y \\ u \end{pmatrix},
$$

where $y$ is the height above the axis and $u = n\tan\theta \approx n\theta$ is the **reduced angle**: the geometric inclination scaled by the local index. Using $u$ rather than $\theta$ makes both elementary moves linear; details of the sign choice are discussed in Section 7.

**Propagation** across a reduced length τ in a homogeneous medium leaves the angle alone and advances the height at the rate set by that angle:

$$
\mathbf{T}(\tau) = \begin{pmatrix} 1 & \tau \\ 0 & 1 \end{pmatrix},
\qquad
y' = y + \tau\,u, \quad u' = u.
$$

**Refraction** by a thin component of power φ bends the ray without moving it: the height is untouched, the reduced angle loses φ times the height at which the ray meets the component:

$$
\mathbf{R}(\phi) = \begin{pmatrix} 1 & 0 \\ -\phi & 1 \end{pmatrix},
\qquad
y' = y, \quad u' = u - \phi\,y.
$$

Both matrices are shears. The sign in $\mathbf{R}$ is the convention in which a positive-power (converging) component tilts a ray above the axis downward, toward the axis.

## 4. How the reduction formula is deduced

### 4.1 Compose the two shears

A ray entering at height $y_1$ with reduced angle $u_1$ undergoes three steps:

1. **First component**: $u_1^{+} = u_1 - \phi_1 y_1$, height still $y_1$.
2. **Propagation** over $\tau$: the height changes at the rate of the reduced angle,

$$
y_2 = y_1 + \tau\,u_1^{+}, \qquad u_2 = u_1^{+}.
$$

3. **Second component**: $u'_2 = u_2 - \phi_2 y_2$.

Substituting step 2 into step 3 turns the four elementary equations into two:

$$
y_2 = (1 - \phi_1\tau)\, y_1 + \tau\, u_1, \tag{1}
$$

$$
u'_2 = -\left(\phi_1 + \phi_2 - \phi_1\phi_2\tau\right) y_1 + (1 - \phi_2\tau)\, u_1. \tag{2}
$$

Equation (2) is the whole story. Written as a matrix,

$$
\mathbf{M} = \mathbf{R}(\phi_2)\,\mathbf{T}(\tau)\,\mathbf{R}(\phi_1)
= \begin{pmatrix} 1-\phi_1\tau & \tau \\ -\left(\phi_1+\phi_2-\phi_1\phi_2\tau\right) & 1-\phi_2\tau \end{pmatrix}.
$$

### 4.2 Read off the power: parallel incidence

The definitional experiment for power is: send parallel light in and measure the bend. For a single thin component of power φ, a parallel ray at height $y_1$ ($u_1 = 0$) leaves at reduced angle $- \phi y_1$.

For the two-component system, Eq. (2) with $u_1=0$ gives

$$
u'_2 = -\left(\phi_1 + \phi_2 - \phi_1\phi_2\tau\right) y_1.
$$

Because the deflected angle is proportional to $y_1$ with a single coefficient—the same law a lone component obeys—the coefficient *is* the system power:

$$
\boxed{\;\phi = \phi_1 + \phi_2 - \phi_1\phi_2\,\tau\,.}
$$

### 4.3 What the cross term means physically

Why is the answer not simply $\phi_1+\phi_2$? Track the parallel ray (small $u_1$): the first component kicks it, tilting it by $-\phi_1 y_1$. Left alone it would cross the second component at its original height, and the second component would add a plain $-\phi_2 y_1$. But the tilt acquired at the first component costs height: over the reduced gap τ the ray drops by $\tau\phi_1 y_1$, so it reaches the second component at

$$
y_2 = (1 - \phi_1\tau)\, y_1
$$

instead of $y_1$. The second component therefore contributes

$$
-\phi_2\,y_2 = -\phi_2 y_1 + \phi_1\phi_2\,\tau\, y_1,
$$

and the term $-\phi_1\phi_2\tau$ is precisely that correction. It is the penalty for the fact that "bend, slide, bend" is not the same as "bend twice at the same height": the first component alters the height at which the second one can act.

![Height bookkeeping behind the cross term.](./images/cross_term.svg)

**Figure 2.** Where the $-\phi_1\phi_2\tau$ term comes from. The dashed grey line is the parallel ray as it would travel had the first component not bent it: it would cross the second component at height $y_1$. The solid ray is the actual one: the first bend tilts it downward, so over the intermediate space its height falls by $\Delta y = \phi_1\tau y_1$, and it meets the second component at the lower height $y_2 = (1-\phi_1\tau)y_1$ (schematic, not to scale). The second component therefore acts on a ray sitting at $y_2$ rather than $y_1$, and the deflection it supplies differs from $-\phi_2 y_1$ by exactly $\phi_1\phi_2\tau y_1$—the quadratic cross term in the system power. No gap ($\tau = 0$) and no first bend ($\phi_1 = 0$) both make $\Delta y$ vanish, which is why the correction disappears in either limit.

Two signatures support this reading:

- The correction is proportional to the gap τ. In *contact (τ → 0)* the formula reduces to the additive rule $\phi \to \phi_1 + \phi_2$, the familiar diopter addition of glued lenses in air.
- The correction is quadratic in the powers: it needs *both* components, each contributing one bend. A single component (φ₂ = 0) leaves $\phi = \phi_1$ unchanged, as it must.

## 5. Where the principal planes move

The matrix in Eq. (1)–(2) is not yet the reduced system: it still mixes a landing at P₁ with a departure from P₂′. The reduction asks that the *same* matrix be re-drawn as

$$
\mathbf{M} = \mathbf{T}(\tau_2)\,\mathbf{R}(\phi)\,\mathbf{T}(\tau_1),
$$

that is, as a genuine thin component (the known, reduced power φ) preceded by a translation of reduced length $\tau_1$ and followed by one of length $\tau_2$. Expanding,

$$
\mathbf{T}(\tau_2)\,\mathbf{R}(\phi)\,\mathbf{T}(\tau_1)
= \begin{pmatrix} 1-\phi\tau_2 & \tau_1+\tau_2-\phi\,\tau_1\tau_2 \\ -\phi & 1-\phi\tau_1 \end{pmatrix}.
$$

Matching the (1,1), (2,1) and (2,2) entries against the composed matrix:

- Lower-left entry: $- \phi$ matches by definition of φ (Section 4.2);
- Lower-right: $1-\phi\tau_1 = 1-\phi_2\tau$, so the front plane of the reduced component lies a reduced distance

$$
\tau_1 = \frac{\phi_2}{\phi}\,\tau
$$

**after** P₁;
- Upper-left: $1-\phi\tau_2 = 1-\phi_1\tau$, so the rear plane is a reduced distance

$$
\tau_2 = \frac{\phi_1}{\phi}\,\tau
$$

**before** P₂′.

The upper-right entry is then automatic: substituting both gives

$$
\tau_1 + \tau_2 - \phi\,\tau_1\tau_2
= \frac{(\phi_1+\phi_2)\tau}{\phi} - \frac{\phi_1\phi_2\tau^2}{\phi}
= \frac{(\phi_1+\phi_2-\phi_1\phi_2\tau)\,\tau}{\phi} = \tau,
$$

which is exactly the (1,2) entry of the composed matrix. The three remaining matches force the fourth; no extra freedom is left.

**Reduced to physical shifts.** The reduced distances τ₁, τ₂ are lengths in the respective media, so they are multiplied by the local index to give ordinary distances:

$$
\boxed{\;\frac{d}{n} = \frac{\phi_2}{\phi}\,\tau,\qquad
\frac{d'}{n'} = -\,\frac{\phi_1}{\phi}\,\tau\;}
$$

or, written with the geometric length t,

$$
d = \frac{n}{n_2}\,\frac{\phi_2}{\phi}\,t,
\qquad
d' = -\,\frac{n'}{n_2}\,\frac{\phi_1}{\phi}\,t.
$$

The sign of d′ carries real content: the rear principal plane shifts *toward the first component* (opposite to the ray direction). The rule of thumb is intuitive—the equivalent bend sits closer to the stronger component. If the first component dominates (φ₁ ≫ φ₂), then $\tau_2$ is large and the rear plane jumps far backward ($d'$ is large and negative); the whole system behaves as if it bent light near the front. If the second component dominates, the *front* plane is dragged forward instead.

The planes P and P′ are, by construction, planes of unit (positive) transverse magnification: a segment crossing P at height y crosses P′ at the same height y, because between them the ray sees only the thin component, which preserves height.

## 6. Consequences and consistency checks

**Focal lengths and back focal distance.** The equivalent system focuses parallel light exactly like a single component of power φ in a medium n′:

$$
f_R' = \frac{n'}{\phi}.
$$

The back focal distance—measured from the last surface, P₂′—is shorter than $f_R'$ when the system is asymmetric. A parallel ray enters at height $y_1$, leaves P₂′ at height $y_2=(1-\phi_1\tau)y_1$ with reduced angle $-\phi y_1$, and crosses the axis a further reduced distance $y_2/(\phi y_1) = (1-\phi_1\tau)/\phi$ downstream. In physical units,

$$
\text{BFD} = n'\,\frac{1-\phi_1\tau}{\phi}
= \frac{n'}{\phi} - \frac{n'}{\phi}\,\phi_1\tau
= \frac{n'}{\phi} + d' \;\equiv\; f_R' + d',
$$

the last step using $d' = -n'\phi_1\tau/\phi$ from Section 5.

The identity $\text{BFD} = f_R' + d'$ is just the statement that the rear focal point is pinned at $f_R'$ past the *moved* rear plane: shift the plane, and the measured back focal distance shifts with it.

**Limiting cases.**

- *Contact (τ → 0).* φ → φ₁+φ₂ and d = d′ = 0: the equivalent system is the two components glued, principal planes back at their original spots, BFD = n′/φ.
- *Inert second component (φ₂ = 0).* φ = φ₁, d = 0, and d′ = −(n′/n₂)t: the front plane does not move; the rear plane recedes through the inert component by the full optical gap (n′/n₂)t, which is exactly the "stretch" a powerless slab imposes on a ray bundle. When n′ = n₂ this is just −t.
- *Afocal limit (φ → 0).* The shift formulas d, d′ diverge. This is not a bug: a telescope has no finite principal planes—its planes sit at infinity, which is precisely what a diverging ratio φ₂/φ, φ₁/φ encodes.

## 7. Why τ is the only honest distance

Every propagation step above carries τ = t/n, never t. The reason is self-consistency of the paraxial frame: the refraction matrix $\mathbf{R}(\phi)$ takes the simple shear form $\begin{pmatrix}1&0\\-\phi&1\end{pmatrix}$ only because the second state component is the *reduced* angle u = nθ; the translation matrix that must pair with it is then forced to have the reduced length τ in its (1,2) entry (height gain per unit reduced angle per unit reduced length). Bare geometric lengths mix media inconsistently and break the linear bookkeeping mid-chain. When the reduced quantities are converted back with the local indices (d = nτ₁, d′ = n′τ₂), the physical shifts pop out with the n/n₂ and n′/n₂ coefficients of Section 2. This is the same discipline that requires the intermediate gap to be measured from the first component's *rear* plane to the second component's *front* plane—the planes where rays actually change state.

## 8. Reading the formulas backward: how to reduce a long chain

The two-component rules are applied repeatedly, and at each step only the *gap* changes: after reduction, the intermediate quantity τ is computed from the newly formed rear principal plane to the front principal plane of the next component. Nothing else in the four formulas changes. This is the sense in which the method is a genuine reduction rather than a result for one specific pair.

Two operational cautions follow from the derivation. First, the power formula's cross term must not be forgotten: it vanishes only when the components touch or when one power is zero—never for an arbitrary gap. Second, the principal-plane shifts are measured from P₁ and P₂′ respectively, so converting them into flange distances or mechanical assemblies requires adding them to whatever vertex-to-plane offsets the real (thick) components have; the reduced system is a complete but *thin* stand-in.

## References

1. Greivenkamp, J. E. *Field Guide to Geometrical Optics* (Vol. 1). SPIE Press, 2004: 12–13. — the Gaussian-reduction equations summarized here.
2. Greivenkamp, J. E. *Gaussian Reduction*. OPTI-502 Optical Design and Instrumentation I, College of Optical Sciences, University of Arizona. — paraxial-raytrace derivation of system power and principal-plane shifts.
3. Born, M., & Wolf, E. *Principles of Optics* (7th ed.). Cambridge University Press, 1999: §4.4, §4.6. — equivalent systems via Gaussian optics and projective (linear-fractional) transformation of ray data.