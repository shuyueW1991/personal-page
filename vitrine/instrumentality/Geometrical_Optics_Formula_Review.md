# Geometrical Optics — Formula Review
**Field Guide to Geometrical Optics, John E. Greivenkamp (SPIE FG01)**

Page numbers are the printed pages (p.1–p.119). p.1–p.104 contain the formulas; p.105–106 are blank; p.107–119 are bibliography/index (no formulas).

- Unprimed = object space; primed = image space. `n` index, `R` radius, `φ` power, `f_E=1/φ`, `τ=t/n`, `ω=nu`.
- `z, z'` = Gaussian distances from `P, P'`; `z_N, z'_N` = Newtonian distances from `F, F'`. See Fig. 1.
- The book prints `z, z'` for both coordinate sets; this review writes `z_N, z'_N` for the Newtonian pair.
- `Reused on` lists later pages where a formula is reused; full index in §10.

## 0. Cardinal Points and Distance Origins

![Cardinal points and distance origins](figs/cardinal_points.png)

*Fig. 1. Cardinal points, focal lengths, Gaussian/Newtonian coordinates, and vertex distances (positive system).*

| Symbol | From | To | Sign in Fig. 1 |
|---|---|---|---|
| `z` | P | object | − |
| `z'` | P′ | image | + |
| `z_N` | F | object | − |
| `z'_N` | F′ | image | + |
| `s` | V | object | − |
| `s'` | V′ | image | + |
| `f_F` | P | F | − |
| `f'_R` | P′ | F′ | + |
| `d` | V | P | + |
| `d'` | V′ | P′ | − |
| `FFD` | V | F | − |
| `BFD` | V′ | F′ | + |

*Signs are for the positive system in Fig. 1; reverse them for a negative system.*

$$z_N=z-f_F \qquad z'_N=z'-f'_R$$
$$s=z+d \qquad s'=z'+d'$$
$$\mathrm{BFD}=f'_R+d' \qquad \mathrm{FFD}=f_F+d$$

---

## Navigation

| Section | Pages | Content |
|---|---|---|
| §1 | p.1–12 | sign conventions, OPL, Snell, Gaussian optics |
| §2 | p.13–24 | reduction, thick/thin lenses, vertex distances, raytrace |
| §3 | p.25–36 | pupils, FOV, vignetting, telecentricity, depth |
| §4 | p.37–61 | mirrors, prisms, objectives, telescopes, microscopes, illumination |
| §5 | p.62–69 | dispersion, glass, prisms, chromatic aberration |
| §6 | p.70–83 | wavefront expansion, SA, coma, astigmatism, field curvature, distortion |
| §7 | p.84–93 | radiometry, photometry, diffraction, eye |
| §8 | p.94–100 | formats, photography, scanners, matrices, trigonometry |
| §9 | p.101–104 | book Equation Summary |
| §10 | — | reused-formula index |
| §11 | — | symbols |
| §12 | — | page coverage |

---

## §1 Fundamentals and Gaussian Optics (p.1–12)

### p.1 Sign Conventions

- Optical axis: `z`; light travels left to right; indices positive.
- Directed distances: right/up positive; angles counter-clockwise positive.
- `R` = vertex→center of curvature; after reflection all indices change sign.

- Reused on: p.4, p.5, p.22, p.23, p.83

### p.2 Basic Concepts
$$n\equiv\frac{c}{v}\qquad v=\frac{c}{n}$$
$$c=2.99792458\times10^{8}\ \text{m/s}$$
$$\lambda=\frac{v}{\nu}\quad(\text{vacuum: }\lambda=c/\nu),\qquad w=\frac{1}{\lambda}\ [\mathrm{cm^{-1}}]$$

- After reflection, `n` is negative.

- Reused on: p.62, p.64

### p.3 Optical Path Length
$$\mathrm{OPL}=\int_a^b n(s)\,ds \qquad \xrightarrow{\text{uniform}}\qquad \mathrm{OPL}=nd$$

- Fermat: stationary OPL; perfect imaging ⇒ equal OPL from object point to image point.

- Reused on: p.71, p.89

### p.4 Refraction and Reflection
$$n_1\sin\theta_1=n_2\sin\theta_2 \qquad(\text{parallel interfaces: }n\sin\theta\ \text{conserved})$$
$$\theta_1=-\theta_2 \qquad n_2=-n_1 \quad(\text{reflection = refraction with }n_2=-n_1)$$
$$\sin\theta_C=\frac{n_2}{n_1}\qquad(\text{at }\theta_2=90^\circ)$$
$$\rho=\left(\frac{n_2-n_1}{n_2+n_1}\right)^2\qquad(\text{normal incidence, no absorption})$$

- TIR for `θ₁>θ_C`; reflectance at normal incidence, no absorption.

- Reused on: p.39, p.42, p.57, p.65, p.66, p.84

### p.5 Optical Spaces

- `N` surfaces ⇒ `N+1` optical spaces; real/virtual left-right rules reverse in a negative-index space.

### p.6 Gaussian Optics
$$m\equiv\frac{h'}{h}$$

| Point / plane | Meaning | Magnification |
|---|---|---|
| F, F′ | front / rear focal point or plane | `m=∞` / `m=0` |
| P, P′ | front / rear principal plane | `m=1` / `m=1` |

- Reused on: p.8–10, p.15, p.17, p.27, p.29, p.33, p.36, p.44, p.52, p.54

### p.7 Refractive and Reflective Surfaces
$$\phi=(n'-n)C=\frac{n'-n}{R}\qquad C=\frac{1}{R}$$
$$f=f_E\equiv\frac{1}{\phi}$$
$$f_F=-\frac{n}{\phi}=-nf_E \qquad f'_R=\frac{n'}{\phi}=n'f_E$$
$$f_E=-\frac{f_F}{n}=\frac{f'_R}{n'} \qquad \frac{f'_R}{f_F}=-\frac{n'}{n}$$
$$\phi=-2nC=-\frac{2n}{R}$$
$$f_F=f'_R=-\frac{n}{\phi}=-nf_E=\frac{R}{2}=\frac{1}{2C}$$

- Mirror: `n'=-n`.

- Reused on: p.8, p.9, p.11, p.13–15, p.17, p.20, p.22, p.23, p.28, p.43, p.44, p.46, p.48, p.68, p.69, p.75, p.90, p.92, p.94

### p.8 Newtonian Equations
$$z_N=-\frac{f_F}{m}\qquad \frac{z_N}{n}=\frac{f_E}{m}$$
$$z'_N=-mf'_R\qquad \frac{z'_N}{n'}=-mf_E$$
$$z_N z'_N=f_Ff'_R\qquad \left(\frac{z_N}{n}\right)\left(\frac{z'_N}{n'}\right)=-f_E^2$$
$$f_E=-\frac{f_F}{n}=\frac{f'_R}{n'}\qquad f=f_E\equiv\frac{1}{\phi}$$

- Reused on: p.18, p.51, p.101

### p.9 Gaussian Equations
$$z=-\frac{(1-m)}{m}f_F\qquad \frac{z}{n}=\frac{(1-m)}{m}f_E$$
$$z'=(1-m)f'_R\qquad \frac{z'}{n'}=(1-m)f_E$$
$$m=-\left(\frac{z'}{z}\right)\left(\frac{f_F}{f'_R}\right)\qquad m=\frac{z'/n'}{z/n}$$
$$\frac{f'_R}{z'}+\frac{f_F}{z}=1\qquad \frac{n'}{z'}=\frac{n}{z}+\frac{1}{f_E}$$
$$\tau=\frac{t}{n}\qquad \omega=nu$$

- Reused on: p.10, p.13, p.14, p.19, p.22, p.26, p.33, p.35, p.42, p.51, p.54, p.99, p.101

### p.10 Longitudinal Magnification
$$\Delta z=z_2-z_1\qquad \Delta z'=z'_2-z'_1$$
$$m_1=\frac{h'_1}{h_1}\qquad m_2=\frac{h'_2}{h_2}$$
$$\frac{\Delta z'}{\Delta z}=-\left(\frac{f'_R}{f_F}\right)m_1m_2\qquad \frac{\Delta z'/n'}{\Delta z/n}=m_1m_2$$
$$\bar{m}=\left(\frac{n'}{n}\right)m^2\qquad \frac{\Delta z'/n'}{\Delta z/n}=m^2$$

- `m̄` is the local longitudinal magnification.

- Reused on: p.18, p.102

### p.11 Nodal Points
$$z_{PN}=z'_{PN}=f_F+f'_R$$
$$z_{PN}=z'_{PN}=(n'-n)f_E\qquad m_N=-\frac{f_F}{f'_R}=\frac{n}{n'}$$
$$m\equiv\frac{h'}{h}=\frac{z'_N}{z_N}\qquad(\text{when }n=n':\ m=z'/z)$$

- Nodal points have unit angular magnification.

- Reused on: p.14, p.16, p.34, p.90

### p.12 Object-Image Zones

| System | Object zones | Image zones (m) |
|---|---|---|
| Positive `φ>0, n'>0` | A \| B \| C | B′ \| C′ \| A′ (m>1; 1>m>0; m<0) |
| Positive, reflective `φ>0, n'<0` | A \| B \| C | A′ \| C′ \| B′ (m<0; 0<m<1; m>1) |
| Negative `φ<0, n'>0` | A \| B \| C | C′ \| A′ \| B′ (m<0; 0<m<1; m>1) |
| Negative, reflective `φ<0, n'<0` | A \| B \| C | B′ \| A′ \| C′ (m>1; 1>m>0; m<0) |

---

## §2 Gaussian Reduction and Paraxial Raytrace (p.13–24)

### p.13 Gaussian Reduction
$$\phi=\phi_1+\phi_2-\phi_1\phi_2\tau \qquad \tau=\frac{t}{n_2}$$
$$\frac{d}{n}=\frac{\phi_2}{\phi}\tau \qquad \frac{d'}{n'}=-\frac{\phi_1}{\phi}\tau$$

- Pairwise reduction; repeat for multiple elements.

- Reused on: p.15, p.22, p.23, p.101

### p.14 Thick and Thin Lenses
$$\tau=\frac{t}{n}\qquad \phi_1=(n-1)C_1\qquad \phi_2=-(n-1)C_2$$
$$\phi=(n-1)\left[C_1-C_2+(n-1)C_1C_2\tau\right]$$
$$d=\frac{\phi_2}{\phi}\tau \qquad d'=-\frac{\phi_1}{\phi}\tau$$
$$\phi=(n-1)(C_1-C_2)\qquad d=d'=0$$
$$\phi\approx\phi_1+\phi_2-\phi_1\phi_2t \qquad d=\frac{\phi_2}{\phi}t \qquad d'=-\frac{\phi_1}{\phi}t$$
$$\phi\,[\mathrm{D}]=\frac{1}{f_E\,[\mathrm{m}]}$$

- Thin lens: `t→0`. Diopter: `φ[D]=1/f_E[m]`.

- Reused on: p.36, p.60, p.99

### p.15 Vertex Distances
$$\mathit{BFD}=f'_R+d' \qquad \mathit{FFD}=f_F+d$$
$$s=z+d \qquad s'=z'+d'$$
$$m=\frac{(z'/n')}{(z/n)}=\frac{nu}{n'u'}=\frac{\omega}{\omega'}$$

- Reused on: p.20, p.22, p.23, p.43, p.44, p.99

### p.16 Thin Lens Imaging
$$f=f_E=f'_R=-f_F=\frac{1}{\phi}$$
$$\frac{1}{z'}=\frac{1}{z}+\frac{1}{f}$$
$$\frac{1}{m}=1+\frac{z}{f} \qquad m=1-\frac{z'}{f}$$
$$m=\frac{h'}{h}=\frac{z'}{z}=\frac{u}{u'}$$
$$L=z'-z=-\frac{(1-m)^2}{m}f_E$$

- 1:1 imaging: `m=-1`, `L=4f_E`.

- Reused on: p.27, p.29, p.35, p.36, p.43, p.68, p.69, p.76, p.77, p.102

### p.17 Object-Image Conjugates
$$z'\approx f\qquad L=z'-z\approx f-z\qquad m=\frac{z'}{z}\approx\frac{f}{z}$$
$$z\approx-f\qquad L=z'-z\approx z'+f\qquad m=\frac{z'}{z}\approx-\frac{z'}{f}$$

- Real object `z<0`, virtual object `z>0`; real image `z'>0`, virtual image `z'<0`.

### p.18 Afocal Systems
$$m=\frac{f_{F2}}{f'_{R1}} \qquad m=-\frac{f_{E2}}{f_{E1}}=-\frac{f_2}{f_1}$$
$$\bar{m}=\frac{n'}{n}m^2 \qquad \frac{\Delta z'/n'}{\Delta z/n}=m^2$$
$$m=\frac{h'}{h} \qquad z'_A=\bar{m}z_A$$

- Afocal: `φ=0`; cardinal points are undefined.

- Reused on: p.34, p.44, p.46, p.47, p.52, p.99, p.102

### p.19 Paraxial Optics
$$u=\sin U=\tan U$$
$$\omega=nu\qquad \phi=(n'-n)C\qquad \tau'=\frac{t'}{n'}$$
$$\text{Refraction/reflection:}\quad n'u'=nu-y\phi \qquad \omega'=\omega-y\phi$$
$$\text{Transfer:}\quad y'=y+u't' \qquad y'=y+\omega'\tau'$$
$$\text{Reverse refraction/reflection:}\quad nu=n'u'+y\phi \qquad \omega=\omega'+y\phi$$
$$\text{Reverse transfer:}\quad y=y'-u't' \qquad y=y'-\omega'\tau'$$

- YNU raytrace; reverse raytrace included.

- Reused on: p.20–23, p.81, p.98, p.102

### p.20 Paraxial Raytrace
$$\phi=-\frac{n'u'_k}{y_1}=-\frac{\omega'_k}{y_1}\qquad f_E=\frac{1}{\phi}\qquad f'_R=\frac{n'}{\phi}$$
$$\mathit{BFD}=-\frac{n'y_k}{\omega'_k}=-\frac{y_k}{u'_k}\qquad d'=\mathit{BFD}-f'_R$$
$$\phi=\frac{nu_1}{y_k}=\frac{\omega_1}{y_k}\qquad f_E=\frac{1}{\phi}\qquad f_F=-\frac{n}{\phi}$$
$$\mathit{FFD}=-\frac{ny_1}{\omega_1}=-\frac{y_1}{u_1}\qquad d=\mathit{FFD}-f_F$$

- Rear/front cardinal points from a ray parallel to the axis.

### p.21 YNU Raytrace Worksheet

- Worksheet columns: `Surface | C | t | n | -φ | t/n | y | nu | u`.
- `-φ` times `y` adds to `nu`; `t/n` times `nu` adds to `y`.

### p.22 Cassegrain Objective Example (1)
$$R_1=-200\ \mathrm{mm},\quad t=-80\ \mathrm{mm},\quad R_2=-50\ \mathrm{mm}$$
$$n_1=1,\quad n_2=-1,\quad n_3=n'=1$$
$$C_1=-0.005\ \mathrm{mm^{-1}},\quad C_2=-0.02\ \mathrm{mm^{-1}}$$
$$\omega'=\omega-y\phi \qquad y'=y+\omega'\tau'$$

| Surface | Object | V | V′ | F′ |
|---|---|---|---|---|
| C | — | −0.005 | −0.02 | — |
| t | ∞ | −80 | BFD | — |
| n | 1.0 | −1.0 | 1.0 | — |
| −φ | — | −0.01 | 0.04 | — |
| t/n | ∞ | 80 | 100 | — |
| y | 1.0 | 1.0 | 0.2 | 0.0 |
| nu | 0.0 | −0.01 | −0.002 | — |
| u | 0.0 | 0.01 | −0.002 | — |

- Folded system: `n₂=-1`; `WD = BFD + t`.

### p.23 Cassegrain Objective Example (2)
$$\phi=-\frac{n'u'_2}{y_1}=-\frac{-0.002}{1.0}=0.002\ \mathrm{mm^{-1}}\qquad f'_R=f_E=\frac{1}{\phi}=500\ \mathrm{mm}$$
$$\mathit{BFD}=-\frac{y_2}{u'_2}=-\frac{0.2}{-0.002}=100\ \mathrm{mm}$$
$$d'=\mathit{BFD}-f'_R=\mathit{BFD}-f_E=-400\ \mathrm{mm}$$
$$\mathit{WD}=\mathit{BFD}+t=20\ \mathrm{mm}$$
$$\phi_1=(n_2-n)C_1=0.01\ \mathrm{mm^{-1}}\qquad \phi_2=(n'-n_2)C_2=-0.04\ \mathrm{mm^{-1}}\qquad \tau=\frac{t}{n_2}=80\ \mathrm{mm}$$
$$\phi=\phi_1+\phi_2-\phi_1\phi_2\tau=0.002\ \mathrm{mm^{-1}}$$
$$d'=-n'\frac{\phi_1}{\phi}\tau=-400\ \mathrm{mm}\qquad \mathit{BFD}=f'_R+d'=100\ \mathrm{mm}\qquad \mathit{WD}=\mathit{BFD}+t=20\ \mathrm{mm}$$

### p.24 Stops and Pupils
$$\text{Aperture Stop}\ \Rightarrow\ \min_k\left|\frac{a_k}{\tilde{y}_k}\right|$$

- Aperture stop: minimum `|a_k/ỹ_k|`.

---

## §3 Stops, Pupils, Field, and Depth (p.25–36)

### p.25 Marginal and Chief Rays
$$\text{Image:}\quad \bar{y}=h',\quad y=0$$
$$\text{Pupil:}\quad y=h_{\mathrm{PUPIL}},\quad \bar{y}=0$$

- Image: `ȳ=h'`, `y=0`; pupil: `y=h_PUPIL`, `ȳ=0`.

### p.26 Pupil Locations
$$y=\tilde{y}\left|\frac{a_k}{\tilde{y}_k}\right|_{\min} \qquad u=\tilde{u}\left|\frac{a_k}{\tilde{y}_k}\right|_{\min}$$
$$\frac{-1}{z'_S}=\frac{-1}{z_S}+\frac{1}{f_{FG}}\qquad(\text{in air})$$

- EP = image of the stop through the front group, traced in reverse with `n<0`.

### p.27 Field of View
$$\mathit{HFOV}=\theta_{1/2}\ \text{or}\ h$$
$$\tan\theta_{1/2}=\frac{h}{L}\qquad \bar{u}=\tan\theta_{1/2}=\frac{h}{L}$$
$$\bar{u}=\tan\theta_{1/2}\approx\frac{h'}{f}\qquad h'\approx f\tan\theta_{1/2}=f\bar{u}\qquad z'\approx f$$

- FOV/HFOV; FOB 0 on axis, FOB 1 at the HFOV edge.

### p.28 Lagrange Invariant
$$H\ (\equiv\mathcal{K})=n\bar{u}y-nu\bar{y}=\bar{\omega}y-\omega\bar{y}$$
$$\text{Image:}\ H=-nu\bar{y}=-\omega\bar{y}\qquad \text{Pupil:}\ H=n\bar{u}y=\bar{\omega}y$$
$$y_3=Ay_1+By_2\qquad u_3=Au_1+Bu_2$$
$$A=\frac{I_{32}}{I_{12}}\qquad B=\frac{I_{13}}{I_{12}}\qquad I_{ij}=nu_i y_j-nu_j y_i$$
$$n^2A\Omega=\pi^2H^2$$

- `H` (𝒦) is invariant on refraction and transfer; `I` for any two rays.

- Reused on: p.29, p.85, p.98, p.102

### p.29 Numerical Aperture and F-Number
$$\mathit{NA}\equiv n_k|\sin U_k|\approx n_k|u_k|$$
$$f/\#\equiv\frac{f_E}{D_{EP}}\qquad D_{EP}\ \text{(entrance pupil diameter)}$$
$$f/\#\approx\frac{1}{2\mathit{NA}}\qquad(\text{image-space NA})$$
$$f/\#_W\equiv\frac{1}{2\mathit{NA}}\approx(1-m)f/\#=(1-m)\frac{f_E}{D_{EP}}$$
$$H=n\bar{u}y_{\mathrm{PUPIL}}=n'\bar{u}'y'_{\mathrm{PUPIL}}\qquad m_{\mathrm{PUPIL}}=\frac{y'_{\mathrm{PUPIL}}}{y_{\mathrm{PUPIL}}}=\frac{n\bar{u}}{n'\bar{u}'}=\frac{\bar{\omega}}{\bar{\omega}'}$$

- f-stops step by √2.

- Reused on: p.35, p.58, p.88, p.89, p.104

### p.30 Ray Bundles
$$\bar{y}=0\ (\text{on-axis object or stop})$$
$$|y_{\max}|=|y|+|\bar{y}|$$

- On-axis bundle is circular; off-axis bundle is centered on the chief ray.

### p.31 Vignetting
$$\text{Unvignetted:}\quad a\ge |y|+|\bar{y}|$$
$$\text{Fully vignetted:}\quad a\le|\bar{y}|-|y|\quad\text{and}\quad a\ge|y|$$

- Unvignetted and fully vignetted conditions.

### p.32 More Vignetting
$$\text{Half vignetted:}\quad a=|\bar{y}|\quad\text{and}\quad a\ge|y|$$

- Half vignetting; irradiance falls from full to zero across the vignetted FOV.
- Cosine-fourth law: `E∝cos⁴θ` (reused on p.85).

- Reused on: p.85

### p.33 Telecentricity
$$\text{Image-space telecentric (AS at front focal plane):}\quad \bar{y}'=\text{const}$$
$$\text{Object-space telecentric (AS at rear focal plane):}\quad \bar{y}=\text{const}$$

- Telecentric in image or object space.

- Reused on: p.34, p.52

### p.34 Double Telecentricity

- Double telecentric ⇒ afocal; stop at the common focal point.

### p.35 Depth of Focus and Depth of Field
$$\mathit{DOF}=\pm b'$$
$$b'=\frac{B'L'_O}{D_{XP}}\approx\frac{B'z'}{D_{EP}}$$
$$\mathit{DOF}\approx\pm B'f/\#_W\approx\pm\frac{B'}{2\mathit{NA}}$$
$$D_{EP}\approx D_{XP}\approx D\qquad L_O<0$$
$$L_{\mathrm{NEAR}}\approx\frac{L_O fD}{fD-L_O B'}\qquad L_{\mathrm{FAR}}\approx\frac{L_O fD}{fD+L_O B'}$$

- Thin lens, stop at the lens; `B'` = blur criterion.

- Reused on: p.36, p.95, p.102

### p.36 Hyperfocal Distance and Scheimpflug Condition
$$L_H=-\frac{fD}{B'}\qquad L_{\mathrm{NEAR}}\approx\frac{L_H}{2}\qquad L_{\mathrm{FAR}}=\infty$$

- `L_H` when `L_FAR→∞`.
- Scheimpflug: tilted object and image planes intersect in the lens plane.

- Reused on: p.102

---

## §4 Optical Systems (p.37–61)

### p.37 Parity and Plane Mirrors

- Even/odd reflections; invert + revert = 180° rotation, no parity change.

### p.38 Systems of Plane Mirrors
$$\text{Two parallel mirrors: image displacement}=2d\qquad(d=\text{mirror separation})$$
$$\gamma=2\alpha\qquad(\alpha=\text{dihedral angle},\ \gamma=\text{ray deviation})$$

- Parallel mirrors: displacement `2d`; dihedral: `γ=2α`.

- Reused on: p.39, p.40

### p.39 Prism Systems

- 90° deviation: `(1R)` right-angle prism, `(2R)` pentaprism, `(2R)` Amici/roof, `(3R)` reflex prism.

### p.40 More Prism Systems

- 180°: `(2R)` Porro, `(3R)` corner cube.
- 45°: `(2R)` 45° prism, `(4R)` Schmidt (3R version without roof).

### p.41 Image Rotation and Erection Prisms
$$\text{Prism rotated by }\theta\ \Rightarrow\ \text{image rotates }2\theta$$

- Image rotation `2θ`; erection prisms give a fixed 180° rotation.

### p.42 Plane Parallel Plates
$$D=t\sin\theta\left[1-\frac{\sqrt{1-\sin^2\theta}}{\sqrt{n^2-\sin^2\theta}}\right]\qquad(\text{in air})$$
$$D\approx t\theta\left(\frac{n-1}{n}\right)$$
$$d\approx\left(\frac{n-1}{n}\right)t\approx\frac{t}{3}\quad(n=1.5)$$
$$\tau=t-d=\frac{t}{n}$$

- Plate displaces but does not deviate; `τ=t/n` is the air-equivalent thickness.

- Reused on: p.57, p.99

### p.43 Objectives

- Objective types: simple, Petzval, telephoto, reverse telephoto; collimator = reversed objective.

### p.44 Zoom Lenses
$$\phi=\frac{1}{f}=\phi_1+\phi_2-\phi_1\phi_2t$$
$$\mathit{BFD}=f+d'=f-\frac{\phi_1}{\phi}t$$
$$t\to(f_1+f_2)\ \Rightarrow\ f\to\infty\quad(\text{afocal})$$

- Zoom: `φ(t)` and `BFD(t)`; afocal at `t=f₁+f₂`.

- Reused on: p.14, p.18, p.43

### p.45 Magnifiers
$$\mathit{MP}=\frac{\bar{u}_M}{\bar{u}_U}=\frac{h'/(z'-s)}{h/d_{NP}}\qquad d_{NP}=-250\ \mathrm{mm}$$
$$\mathit{MP}=\frac{250\ \mathrm{mm}\,(z'-f)}{f(z'-s)}\approx\frac{250\ \mathrm{mm}}{f}$$
$$z'=\infty\quad(\text{relaxed eye})$$
$$\theta=\frac{h\,\mathit{MP}}{250\ \mathrm{mm}}\qquad \mathit{MP}\ge\frac{0.075\ \mathrm{mm}}{h}$$

- Magnifier: `MP≈250 mm/f`.

- Reused on: p.48, p.51, p.54, p.93, p.103

### p.46 Keplerian Telescope
$$\mathit{MP}=\frac{\theta'}{\theta}\qquad |\mathit{MP}|>1\ \text{mag},\quad |\mathit{MP}|<1\ \text{min}$$
$$m=-\frac{f_{EYE}}{f_{OBJ}}\qquad \mathit{MP}=\frac{1}{m}=-\frac{f_{OBJ}}{f_{EYE}}$$
$$t=f_{OBJ}+f_{EYE}$$
$$\mathit{ER}=(1-m)f_{EYE}\qquad D_{XP}=|m|D_{EP}=\frac{D_{EP}}{|\mathit{MP}|}$$

- Keplerian: two positive lenses, `t=f_OBJ+f_EYE`; inverted image.

- Reused on: p.47, p.48, p.50, p.83, p.103

### p.47 Galilean Telescope
$$m=-\frac{f_{EYE}}{f_{OBJ}}\qquad \mathit{MP}=\frac{1}{m}=-\frac{f_{OBJ}}{f_{EYE}}\qquad t=f_{OBJ}+f_{EYE}$$

- Galilean: positive + negative; erect image; XP is internal.

### p.48 Field Lenses
$$f=f_{EYE}$$
$$d'=-\frac{f_{EYE}^2}{f_{FIELD}}$$

- Field lens at the intermediate image; shifts the rear principal plane by `d'`.

- Reused on: p.49, p.50, p.53, p.54, p.58

### p.49 Eyepieces

- Huygens, Ramsden, Kellner eyepieces; ER values.

### p.50 Relays
$$m_R=\frac{z'_R}{z_R}\qquad \mathit{MP}=m_R\mathit{MP}_K=\frac{z'_R\,f_{OBJ}}{z_R\,f_{EYE}}$$

- Relay: `MP=m_R MP_K`.

### p.51 Microscopes
$$m_{OBJ}=\frac{z'_O}{z_O}\qquad \mathit{MP}_{EYE}=\frac{250\ \mathrm{mm}}{f_{EYE}}$$
$$m_V=m_{OBJ}\mathit{MP}_{EYE}=\frac{z'_O}{z_O}\frac{250\ \mathrm{mm}}{f_{EYE}}$$
$$m_{OBJ}=-\frac{\mathit{OTL}}{f_{OBJ}}\qquad m_V=-\frac{\mathit{OTL}}{f_{OBJ}}\frac{250\ \mathrm{mm}}{f_{EYE}}$$
$$\mathit{NA}=n\sin\theta$$

- Microscope: visual magnification `m_V`; OTL is a Newtonian distance.

- Reused on: p.52, p.93, p.103

### p.52 Microscope Terminology
$$m_{OBJ}=-\frac{f_{TUBE}}{f_{OBJ}}$$

- Infinity-corrected objective: `m_OBJ=-f_TUBE/f_OBJ`.

### p.53 Viewfinders
$$\mathit{MP}<1\qquad t=f_{OBJ}+f_{EYE}$$

- Reverse Galilean viewfinder: `MP<1`; `t=f_OBJ+f_EYE`.

### p.54 Single Lens Reflex and Triangulation
$$z=-\frac{s\,z'}{d}\approx-\frac{s\,f}{d}$$

- SLR; triangulation `z≈-sf/d`.

### p.55 Illumination Systems

- Illumination: diffuse, specular, critical.

### p.56 Diffuse Illumination

- Diffuse illumination: uniform, inefficient.

### p.57 Integrating Spheres and Bars

- Integrating sphere/bar: multiple reflections homogenize the output.

### p.58 Projection Condenser System
$$f/\#_W\ \text{often faster than}\ f/1\quad(\text{source side})$$

- Condenser images the source into the projection-lens pupil; Köhler illumination.

### p.59 Source Mirrors

- Source mirror recovers backward light.

### p.60 Overhead Projector

- Overhead projector: Fresnel condenser + projection lens.

### p.61 Schlieren and Dark Field Systems

- Schlieren/dark field: stop at the source image.

---

## §5 Dispersion and Chromatic Effects (p.62–69)

### p.62 Dispersion
$$\text{Refractivity: }n_d-1 \qquad \text{Principal dispersion: }n_F-n_C$$
$$\nu=V=\frac{n_d-1}{n_F-n_C}\qquad(\text{Abbe number / reciprocal relative dispersion})$$
$$\text{Partial dispersion: }n_d-n_C$$
$$P=P_{d,C}=\frac{n_d-n_C}{n_F-n_C}\qquad(P<0.5)$$
$$P_{X,Y}=\frac{n_X-n_Y}{n_F-n_C}$$

- Abbe number `ν`; partial dispersion `P`.

- Reused on: p.63, p.64, p.67, p.68, p.69, p.103

### p.63 Optical Glass

- Glass map: `n_d` versus `ν`.

### p.64 Material Properties
$$abcdef:\qquad n_d=1.abc\qquad \nu=de.f$$

| Material | Code | `n_d` | ν | P |
|---|---|---|---|---|
| N-FK51* | 487845 | 1.48656 | 84.5 | 0.306 |
| N-BK7 | 517642 | 1.51680 | 64.2 | 0.308 |
| LLF1 | 548458 | 1.54814 | 45.8 | 0.298 |
| N-KzFS4 | 613445 | 1.61336 | 44.5 | 0.301 |
| N-F2 | 620364 | 1.62005 | 36.4 | 0.294 |
| N-SK16 | 620603 | 1.62041 | 60.3 | 0.305 |
| SF2 | 648339 | 1.64769 | 33.9 | 0.292 |
| KzFSN5 | 654396 | 1.65412 | 39.6 | 0.298 |
| N-LaK8 | 713538 | 1.71300 | 53.8 | 0.304 |
| N-LaF21 | 788475 | 1.78800 | 47.5 | 0.301 |
| N-SF6 | 805254 | 1.80518 | 25.4 | 0.287 |
| N-LaSF31 | 881410 | 1.88067 | 41.0 | 0.297 |
| N-LaSF46 | 901316 | 1.90138 | 31.6 | 0.292 |
| Fused Silica | 458678 | 1.45847 | 67.8 | 0.311 |
| PMMA | 492574 | 1.492 | ≈55 | ≈0.33 |
| Polycarbonate | 585299 | 1.585 | ≈30 | ≈0.25 |
| Polystyrene | 590311 | 1.590 | ≈31 | ≈0.26 |
| Water | 333560 | 1.333 | ≈60 | ≈0.33 |

> \* Schott designation; equivalents from Ohara/Hoya.

### p.65 Dispersing Prisms
$$\delta_{\min}=\alpha-2\sin^{-1}\left[n\sin\frac{\alpha}{2}\right]$$
$$n=\frac{\sin\left[(\alpha-\delta_{\min})/2\right]}{\sin(\alpha/2)}$$
$$\frac{d\delta}{d\lambda}=\frac{d\delta}{dn}\frac{dn}{d\lambda}\approx\frac{d\delta_{\min}}{dn}\frac{\Delta n}{\Delta\lambda}\approx\frac{d\delta_{\min}}{dn}\frac{n_F-n_C}{\lambda_F-\lambda_C}$$
$$\frac{d\delta_{\min}}{dn}=-\frac{2\sin(\alpha/2)}{\cos\left[(\alpha-\delta_{\min})/2\right]}$$

- Minimum deviation; prism spectrometer.

- Reused on: p.67, p.103

### p.66 Thin Prisms
$$\delta\approx-(n-1)\alpha$$
$$\vec{\delta}=\vec{\delta}_1+\vec{\delta}_2$$
$$\delta_0=|\vec{\delta}_1|=|\vec{\delta}_2|$$
$$\delta=2\delta_0\sin\beta\qquad(\text{Risley pair, relative rotation }\pm\beta)$$

- Thin prism; Risley pair.

- Reused on: p.67, p.103

### p.67 Thin Prism Dispersion and Achromatization
$$\delta=-(n_d-1)\alpha$$
$$\Delta=-(n_F-n_C)\alpha=\frac{\delta}{\nu}\qquad(\text{F--C dispersion})$$
$$\varepsilon=-(n_d-n_C)\alpha=P\Delta=P\frac{\delta}{\nu}\qquad(\text{C--d secondary dispersion})$$
$$\frac{\alpha_1}{\delta}=\left(\frac{1}{\nu_2-\nu_1}\right)\left(\frac{\nu_1}{n_{d1}-1}\right)$$
$$\frac{\alpha_2}{\delta}=-\left(\frac{1}{\nu_2-\nu_1}\right)\left(\frac{\nu_2}{n_{d2}-1}\right)$$
$$\frac{\varepsilon}{\delta}=\left(\frac{P_2-P_1}{\nu_2-\nu_1}\right)=\frac{\Delta P}{\Delta\nu}$$

- Thin-prism achromatization; secondary spectrum remains.

### p.68 Chromatic Aberration
$$\phi\equiv\frac{1}{f}=(n-1)(C_1-C_2)\qquad(\text{thin lens})$$
$$\delta f=f_C-f_F\qquad \delta\phi=\phi_F-\phi_C$$
$$\frac{\delta f}{f}=\frac{\delta\phi}{\phi}=\frac{1}{\nu}$$
$$\mathit{TA}_{CH}=\frac{r_P}{\nu}\qquad(\text{transverse axial chromatic aberration})$$

- Axial and lateral chromatic aberration.

- Reused on: p.69, p.103

### p.69 Achromatic Doublet
$$\phi=\phi_1+\phi_2\qquad \phi_F=\phi_C$$
$$\frac{\phi_1}{\phi}=\frac{\nu_1}{\nu_1-\nu_2}\qquad \frac{\phi_2}{\phi}=-\frac{\nu_2}{\nu_1-\nu_2}$$
$$\delta\phi_{dC}=\phi_d-\phi_C\qquad \delta f_{Cd}=f_C-f_d$$
$$\frac{\delta\phi_{dC}}{\phi}=\frac{\delta f_{Cd}}{f}=\frac{P_2-P_1}{\nu_2-\nu_1}=\frac{\Delta P}{\Delta\nu}$$
$$\frac{\Delta P}{\Delta\nu}\approx0.00045\qquad \delta f_{Cd}\approx\frac{f}{2200}$$

- Achromatic doublet; secondary color `≈f/2200`.

- Reused on: p.103

---

## §6 Monochromatic Aberrations (p.70–83)

### p.70 Monochromatic Aberrations
$$x_P=\rho\sin\theta\qquad y_P=\rho\cos\theta$$

- Normalized pupil coordinates; `θ` measured from `+y_P`.

### p.71 Rays and Wavefronts
$$W(x_P,y_P)=W_A(x_P,y_P)-W_R(x_P,y_P)$$
$$\varepsilon_Y(x_P,y_P)=-\frac{R}{r_P}\frac{\partial W}{\partial y_P}\qquad \varepsilon_X(x_P,y_P)=-\frac{R}{r_P}\frac{\partial W}{\partial x_P}$$
$$\frac{R}{r_P}=\frac{-1}{n'u'}\approx2f/\#_W$$

- Transverse ray error = wavefront slope.

### p.72 Spot Diagrams
$$\bar{\varepsilon}_Y=\frac{1}{N}\sum_{i=1}^{N}\varepsilon_{Yi}\qquad \bar{\varepsilon}_X=\frac{1}{N}\sum_{i=1}^{N}\varepsilon_{Xi}$$
$$\mathit{RMS}_Y=\left[\frac{1}{\pi}\int_0^{2\pi}\!\!\int_0^1(\varepsilon_Y-\bar{\varepsilon}_Y)^2\rho\,d\rho\,d\theta\right]^{1/2}=\left[\frac{1}{N}\sum_{i=1}^{N}(\varepsilon_{Yi}-\bar{\varepsilon}_Y)^2\right]^{1/2}$$
$$\mathit{RMS}_X=\left[\frac{1}{\pi}\int_0^{2\pi}\!\!\int_0^1(\varepsilon_X-\bar{\varepsilon}_X)^2\rho\,d\rho\,d\theta\right]^{1/2}=\left[\frac{1}{N}\sum_{i=1}^{N}(\varepsilon_{Xi}-\bar{\varepsilon}_X)^2\right]^{1/2}$$
$$\mathit{RMS}_R^2=\mathit{RMS}_Y^2+\mathit{RMS}_X^2$$

- Spot centroid and RMS size.

### p.73 Wavefront Expansion
$$W_{IJK}\ \Rightarrow\ H^I\rho^J\cos^K\theta$$
$$\begin{aligned}
W={}&W_{020}\rho^2 &&\text{Defocus}\\
&+W_{111}H\rho\cos\theta &&\text{Wavefront tilt}\\
&+W_{040}\rho^4 &&\text{Spherical aberration}\\
&+W_{131}H\rho^3\cos\theta &&\text{Coma}\\
&+W_{222}H^2\rho^2\cos^2\theta &&\text{Astigmatism}\\
&+W_{220}H^2\rho^2 &&\text{Field curvature}\\
&+W_{311}H^3\rho\cos\theta &&\text{Distortion}\\
&+W_{060}\rho^6+W_{151}H\rho^5\cos\theta+W_{422}H^4\rho^2\cos^2\theta\\
&+W_{420}H^4\rho^2+W_{511}H^5\rho\cos\theta+W_{240}H^2\rho^4\\
&+W_{242}H^2\rho^4\cos^2\theta+W_{331}H^3\rho^3\cos\theta+W_{333}H^3\rho^3\cos^3\theta\\
&+\text{higher order}
\end{aligned}$$

- Reused on: p.74–81

### p.74 Tilt and Defocus
$$W=W_{111}H\rho\cos\theta=W_{111}Hy_P$$
$$\varepsilon_Y=-\frac{R}{r_P}W_{111}H\qquad \varepsilon_X=0$$
$$\Delta W=\Delta W_{20}\rho^2=\Delta W_{20}(x_P^2+y_P^2)$$
$$\Delta\varepsilon_Y=-2\frac{R}{r_P}\Delta W_{20}\rho\cos\theta=-2\frac{R}{r_P}\Delta W_{20}y_P$$
$$\Delta\varepsilon_X=-2\frac{R}{r_P}\Delta W_{20}\rho\sin\theta=-2\frac{R}{r_P}\Delta W_{20}x_P$$
$$\Delta W_{20}=\frac{\delta z}{8(f/\#)^2}\qquad \delta z=8(f/\#)^2\Delta W_{20}$$
$$W\to W+\Delta W\qquad \varepsilon'_Y=\varepsilon_Y+\Delta\varepsilon_Y\qquad \varepsilon'_X=\varepsilon_X+\Delta\varepsilon_X$$

### p.75 Spherical Aberration
$$W=W_{040}\rho^4=W_{040}(x_P^2+y_P^2)^2$$
$$\varepsilon_Y=-4\frac{R}{r_P}W_{040}\rho^3\cos\theta\qquad \varepsilon_X=-4\frac{R}{r_P}W_{040}\rho^3\sin\theta$$
$$\text{Ray fans:}\quad \varepsilon_Y=-4\frac{R}{r_P}W_{040}y_P^3\qquad \varepsilon_X=-4\frac{R}{r_P}W_{040}x_P^3$$
$$\mathit{TA}=\varepsilon_Y(y_P=1)\qquad \mathit{TA}=-\mathit{LA}\tan U'$$
$$\varepsilon_Z\approx-16(f/\#)^2W_{040}\,y_P^2$$

### p.76 Spherical Aberration and Defocus
$$\mathit{LA}\approx-16(f/\#)^2W_{040}$$

| Focus | `ΔW₂₀` | `δz` |
|---|---|---|
| Mid focus (minimum wavefront variance) | `−W040` | `0.5 LA` |
| Min RMS | `−1.33 W040` | `0.67 LA` |
| Min circle | `−1.5 W040` | `0.75 LA` |
| Marginal focus | `−2 W040` | `LA` |

### p.77 Coma
$$W=W_{131}H\rho^3\cos\theta$$
$$\varepsilon_Y=-\frac{R}{r_P}W_{131}H\rho^2(2+\cos2\theta)\qquad \varepsilon_X=-\frac{R}{r_P}W_{131}H\rho^2\sin2\theta$$
$$\text{Ray fans:}\quad \varepsilon_Y=-3\frac{R}{r_P}W_{131}H\,y_P^2\qquad \varepsilon_X=0$$
$$C_T=-3\frac{R}{r_P}W_{131}\qquad C_S=-\frac{R}{r_P}W_{131}$$

### p.78 Astigmatism
$$W=W_{222}H^2\rho^2\cos^2\theta=W_{222}H^2y_P^2$$
$$\varepsilon_Y=-2\frac{R}{r_P}W_{222}H^2y_P\qquad \varepsilon_X=0$$
$$L\approx8(f/\#)W_{222}H^2\qquad D=\frac{L}{2}\approx4(f/\#)W_{222}H^2$$
$$\text{Sagittal: }\Delta W_{20}=0,\ \delta z=0$$
$$\text{Medial: }\Delta W_{20}=-0.5W_{222}H^2,\ \delta z\approx-4(f/\#)^2H^2W_{222}$$
$$\text{Tangential: }\Delta W_{20}=-W_{222}H^2,\ \delta z\approx-8(f/\#)^2H^2W_{222}$$

- Astigmatism: tangential, sagittal, medial foci.
- Book p.78 prints `f/#` to the first power in `L` and `D`; transcribed as printed.

### p.79 Field Curvature
$$W=W_{220}H^2\rho^2=W_{220}H^2(x_P^2+y_P^2)$$
$$\varepsilon_Y=-2\frac{R}{r_P}W_{220}H^2y_P\qquad \varepsilon_X=-2\frac{R}{r_P}W_{220}H^2x_P$$

| Image surface | `ΔW₂₀` |
|---|---|
| Sagittal | `−W220H²` |
| Medial | `−W220H²−0.5W222H²` |
| Tangential | `−W220H²−W222H²` |
| Petzval | `−W220H²+0.5W222H²` |

### p.80 Distortion
$$W=W_{311}H^3\rho\cos\theta=W_{311}H^3y_P$$
$$\varepsilon_Y=-\frac{R}{r_P}W_{311}H^3\qquad \varepsilon_X=0$$

- Distortion: barrel (`W311>0`) and pincushion (`W311<0`).

### p.81 Combinations of Aberrations
$$S_I=8W_{040}\qquad S_{II}=2W_{131}\qquad S_{III}=2W_{222}$$
$$S_{IV}=4W_{220}-2W_{222}\qquad S_V=2W_{311}$$

| Aberration | `ε_Y` vs `y_P` | `ε_X` vs `x_P` | H |
|---|---|---|---|
| Wavefront tilt `W111` | constant | 0 | `H` |
| Distortion `W311` | constant | 0 | `H³` |
| Defocus `ΔW20` | `y_P` | `x_P` | none |
| Field curvature `W220` | `y_P` | `x_P` | `H²` |
| Astigmatism `W222` | `y_P` | 0 | `H²` |
| Coma `W131` | `y_P²` | 0 | `H` |
| Spherical aberration `W040` | `y_P³` | `x_P³` | none |

### p.82 Conics and Aspherics
$$s(r)=\frac{Cr^2}{1+\sqrt{1-(1+\kappa)C^2r^2}}$$
$$s(r)=\frac{Cr^2}{1+\sqrt{1-(1+\kappa)C^2r^2}}+A_1r^2+A_2r^4+A_3r^6+A_4r^8+\cdots$$

- Conic sag; `κ=0` circle, `-1` parabola, `-1<κ<0` ellipse, `κ<-1` hyperbola.

- Reused on: p.83, p.104

### p.83 Mirror-Based Telescopes
$$\mathit{Sag}=s(r)\approx\frac{r^2}{2R}\qquad(\mathit{Sag}\ll r)$$

- Newtonian, Gregorian, Cassegrain, Ritchey-Chrétien.

---

## §7 Radiometry, Photometry, Diffraction, and the Eye (p.84–93)

### p.84 Radiometry

| Quantity | Symbol | Unit | Definition |
|---|---|---|---|
| Energy | `Q` | J | — |
| Flux / power | `Φ` | W | — |
| Intensity | `I` | W/sr | power per solid angle |
| Irradiance | `E` | W/m² | incident power per area |
| Exitance | `M` | W/m² | emitted power per area |
| Radiance | `L` | W/m²sr | power per projected area per solid angle |

$$\Omega=2\pi(1-\cos\theta_0)\qquad \Omega\approx\frac{\pi r_0^2}{d^2}\approx\pi\theta_0^2$$
$$M=\rho E\qquad(\rho=\text{reflectance; average scene }18\%)$$
$$\text{Lambertian: }L=\text{const}\qquad I=I_0\cos\theta\qquad M=\pi L\qquad \pi L=\rho E$$

- Reused on: p.85, p.86, p.87, p.104

### p.85 Radiative Transfer
$$L=L'\qquad A\Omega=A'\Omega'\qquad m^2=\frac{A'}{A}=\left(\frac{z'}{z}\right)^2$$
$$\Phi=LA\Omega=L'A'\Omega'$$
$$E'=\frac{\pi L}{4(1-m)^2(f/\#)^2}=\frac{\pi L}{4(f/\#_W)^2}=\pi L(\mathit{NA})^2\qquad(\text{camera equation})$$
$$H=E'\Delta t$$
$$n^2A\Omega=\pi^2H^2\qquad(\text{basic throughput})$$

- Camera equation; cosine-fourth law `E∝cos⁴θ`.
- Non-unit index: `n²AΩ` and `L/n²` are invariant.

- Reused on: p.104

### p.86 Photometry
$$683\ \mathrm{lm/W}\ @\ 555\ \mathrm{nm}\ (\text{photopic});\qquad 1700\ \mathrm{lm/W}\ @\ 507\ \mathrm{nm}\ (\text{scotopic})$$
$$I_V:\ \mathrm{cd}=\mathrm{lm/sr}\qquad E_V:\ \mathrm{lx}=\mathrm{lm/m^2}\qquad \mathrm{fc}=\mathrm{lm/ft^2}$$
$$1\ \mathrm{fc}=10.76\ \mathrm{lx}$$
$$L_V:\ \mathrm{fL}=\frac{1}{\pi}\ \mathrm{cd/ft^2}\qquad \mathrm{nt}=\mathrm{cd/m^2}\qquad 1\ \mathrm{fL}=3.426\ \mathrm{nt}$$
$$H_V:\ \mathrm{lx\cdot s}=\mathrm{lm\cdot s/m^2}$$

### p.87 Sources
$$L_\lambda=\frac{2hc^2}{\lambda^5}\frac{1}{e^{hc/\lambda kT}-1}$$
$$h=6.626\times10^{-34}\ \mathrm{J\,s}\quad c=2.998\times10^{8}\ \mathrm{m/s}\quad k=1.381\times10^{-23}\ \mathrm{J/K}$$
$$L_\lambda=\frac{3.742\times10^{-16}\ \mathrm{W\,m^2}}{\pi\lambda^5}\frac{1}{e^{0.01439\ \mathrm{mK}/\lambda T}-1}$$
$$\lambda_{\max}T=2898\ \mu\mathrm{m\,K}\qquad(\text{Wien})$$
$$M=\pi L=\sigma T^4\qquad \sigma=5.6704\times10^{-8}\ \mathrm{W\,m^{-2}K^{-4}}\qquad(\text{Stefan–Boltzmann})$$

- Planck, Wien, Stefan–Boltzmann.

### p.88 Airy Disk
$$E=E_0\left[\frac{2J_1\left(\pi r/(\lambda f/\#_W)\right)}{\pi r/(\lambda f/\#_W)}\right]^2$$
$$D=2.44\lambda f/\#_W$$
$$\text{Resolution}=1.22\lambda f/\#_W\qquad \alpha=\frac{1.22\lambda}{D_{EP}}\qquad(\text{Rayleigh})$$

| Position | Radius r | Peak E | Ring energy |
|---|---|---|---|
| Central maximum | 0 | `1.0 E₀` | 83.9% |
| First zero r₁ | `1.22λf/#_W` | 0 | — |
| First ring | `1.64λf/#_W` | `0.017E₀` | 7.1% |
| Second zero r₂ | `2.24λf/#_W` | 0 | — |
| Second ring | `2.66λf/#_W` | `0.0041E₀` | 2.8% |
| Third zero r₃ | `3.24λf/#_W` | 0 | — |
| Third ring | `3.70λf/#_W` | `0.0016E₀` | 1.5% |
| Fourth zero r₄ | `4.24λf/#_W` | 0 | — |

- Reused on: p.89, p.93, p.104

### p.89 Diffraction and Aberrations
$$\delta z=\pm8(f/\#)^2\Delta W_{20}=\pm2\lambda(f/\#)^2\qquad(\text{Rayleigh focus})$$
$$\mathit{PSF}(x',y')=\left|\mathfrak{F}\left\{\mathrm{cyl}\!\left(\frac{r_P}{D_{XP}}\right)e^{i2\pi W(x_P,y_P)/\lambda}\right\}\right|^2_{f_X=x'/\lambda f,\ f_Y=y'/\lambda f}$$
$$\mathit{MTF}(f_X,f_Y)=\frac{\left|\mathfrak{F}\{\mathit{PSF}(x',y')\}\right|}{\left|\mathfrak{F}\{\mathit{PSF}\}\right|_{f_X=0,f_Y=0}}$$
$$\mathit{SR}=\frac{E'_0}{E_0}$$

- Rayleigh focus; PSF, MTF, Strehl ratio.

- Reused on: p.104

### p.90 Eye
$$f\equiv\frac{1}{\phi}\approx17\ \mathrm{mm}\qquad f'_R=n_Vf\approx23\ \mathrm{mm}\qquad(n_V=1.337)$$

- Eye: `f≈17 mm`, `f'_R≈23 mm`.

- Reused on: p.91, p.92

### p.91 Retina and Schematic Eyes
$$\phi=59.9\ \mathrm{D}\qquad f=16.9\ \mathrm{mm}\qquad f'_R=22.3\ \mathrm{mm}$$

| Surface | R (mm) | t (mm) | n | φ (D) |
|---|---|---|---|---|
| Anterior cornea | 7.8 | 0.55 | 1.3771 | 48.35 |
| Posterior cornea | 6.5 | 3.05 | 1.3374 | −6.11 |
| Anterior lens | 10.2 | 4.00 | 1.420 | 8.10 |
| Posterior lens | −6.0 | 16.60 | 1.336 | 14.00 |

### p.92 Ophthalmic Terminology

- Myopia/hyperopia, far/near point, spectacle and contact lenses, visual astigmatism.

### p.93 More Ophthalmic Terminology
$$\text{Snellen VA }20/XX:\quad \text{20 ft reference} / XX\ \text{ft test distance}$$
$$\mathit{MP}\le0.43\,D_{EP}\quad(D_{EP}\ \mathrm{mm})\qquad m_V\le230\,\mathit{NA}$$

- Snellen VA; IOL and refractive surgery; empty-magnification limits.

---

## §8 Film, Photography, Scanners, and Matrices (p.94–100)

### p.94 Film and Detector Formats

| Film format | Width (mm) | Frame (mm×mm) | Diagonal (mm) |
|---|---|---|---|
| 120 (4:3) | 61.5 | 60×45 | 75.0 |
| 220 (1:1) | 61.5 | 60×60 | 84.9 |
| 220 (7:6) | 61.5 | 70×60 | 92.2 |
| 220 (3:2) | 61.5 | 90×60 | 108.2 |
| 126 (1:1) | 35.0 | 28×28 | 40.0 |
| 110 (4:3) | 16.0 | 17×13 | 21.4 |
| 135 (3:2) | 35.0 | 36×24 | 43.3 |
| Disk (4:3) | — | 11×8 | 13.6 |
| APS Classic (3:2) | 24.0 | 25.0×16.7 | 30.1 |
| APS HDTV (16:9) | 24.0 | 30.2×16.7 | 34.5 |
| APS Panoramic (3:1) | 24.0 | 30.2×10.0 | 31.8 |

| Video format | Image size (mm×mm) | Diagonal (mm) |
|---|---|---|
| 2/3″ | 8.8×6.6 | 11.0 |
| 1/2″ | 6.4×4.8 | 8.0 |
| 1/3″ | 4.8×3.6 | 6.0 |
| 1/4″ | 3.6×2.7 | 4.5 |

### p.95 Photographic Systems
$$H_V=E_V\Delta t=\frac{0.8}{\mathrm{ISO}\#}\qquad(\mathrm{lx\cdot s})$$
$$T=10^{-D}\qquad(T=\text{transmission},\ D=\text{optical density})$$
$$C=B+G\qquad M=B+R\qquad Y=G+R$$
$$W-C-M=B\qquad W-C-Y=G\qquad W-M-Y=R$$

- Exposure `H_V=0.8/ISO#`; density `T=10^-D`; additive/subtractive color.

### p.96 Scanners

- Area, push-broom, flying-spot scanners; progressive/interlace.

### p.97 Rainbows and Blue Skies

- Rainbow at 42°/51°; Rayleigh scattering `∝1/λ⁴`.

### p.98 Matrix Methods
$$\mathbf{R}=\begin{pmatrix}1&0\\-\phi&1\end{pmatrix}\qquad \mathbf{T}=\begin{pmatrix}1&t/n\\0&1\end{pmatrix}$$
$$\begin{pmatrix}y'\\ \omega'\end{pmatrix}=\mathbf{T}_k\mathbf{R}_k\cdots\mathbf{T}_3\mathbf{R}_2\mathbf{T}_2\mathbf{R}_1\mathbf{T}_1\begin{pmatrix}y\\ \omega\end{pmatrix}$$
$$\mathbf{M}_S=\mathbf{T}_k\mathbf{R}_k\cdots\mathbf{T}_3\mathbf{R}_2\mathbf{T}_2\mathbf{R}_1\mathbf{T}_1\qquad \begin{pmatrix}y'\\ \omega'\end{pmatrix}=\mathbf{M}_S\begin{pmatrix}y\\ \omega\end{pmatrix}$$
$$\mathbf{L}=\begin{pmatrix}y&\bar{y}\\ \omega&\bar{\omega}\end{pmatrix}\qquad \mathbf{L}'=\mathbf{M}_S\mathbf{L}$$
$$|\mathbf{L}|=\begin{vmatrix}y&\bar{y}\\ \omega&\bar{\omega}\end{vmatrix}=\bar{\omega}y-\omega\bar{y}=n\bar{u}y-nu\bar{y}=H$$

- Ray matrices; determinant = `H`.

- Reused on: p.99

### p.99 Common Matrices
$$\mathbf{M}_C=\begin{pmatrix}m&0\\-\phi&1/m\end{pmatrix}\qquad \mathbf{M}_A=\begin{pmatrix}m&0\\0&1/m\end{pmatrix}$$
$$\mathbf{M}_F=\begin{pmatrix}0&1/\phi\\-\phi&0\end{pmatrix}\qquad \mathbf{M}_N=\begin{pmatrix}n/n'&0\\-\phi&n'/n\end{pmatrix}$$
$$\mathbf{M}_{\mathrm{THIN}}=\begin{pmatrix}1&0\\-\phi&1\end{pmatrix}\qquad \mathbf{M}_{\mathrm{THICK}}=\begin{pmatrix}1-\phi_1\tau&\tau\\-\phi&1-\phi_2\tau\end{pmatrix}$$
$$\phi=\frac{1}{f}=-C_V\qquad f'_R=-\frac{n'}{C_V}\qquad f_F=\frac{n}{C_V}$$
$$\frac{d}{n}=\frac{D_V-1}{C_V}\qquad \frac{d'}{n'}=\frac{1-A_V}{C_V}$$
$$\frac{\mathit{FFD}}{n}=\frac{D_V}{C_V}\qquad \frac{\mathit{BFD}}{n'}=\frac{A_V}{C_V}$$

### p.100 Trigonometric Identities
$$\sin(-\alpha)=-\sin\alpha\qquad \cos(-\alpha)=\cos\alpha$$
$$\sin\alpha=+\cos(\alpha-90^\circ)=-\sin(\alpha-180^\circ)=-\cos(\alpha-270^\circ)$$
$$\cos\alpha=-\sin(\alpha-90^\circ)=-\cos(\alpha-180^\circ)=+\sin(\alpha-270^\circ)$$
$$\tan\alpha=-\cot(\alpha-90^\circ)=+\tan(\alpha-180^\circ)=-\cot(\alpha-270^\circ)$$
$$\sin^2\alpha+\cos^2\alpha=1\qquad 1+\tan^2\alpha=\sec^2\alpha$$
$$\sin(\alpha\pm\beta)=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta$$
$$\cos(\alpha\pm\beta)=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta$$
$$\sin2\alpha=2\sin\alpha\cos\alpha=\frac{2\tan\alpha}{1+\tan^2\alpha}$$
$$\cos2\alpha=1-2\sin^2\alpha=2\cos^2\alpha-1=\cos^2\alpha-\sin^2\alpha$$
$$\sin^2\alpha=\frac{1}{2}(1-\cos2\alpha)\qquad \cos^2\alpha=\frac{1}{2}(1+\cos2\alpha)$$
$$\sin\alpha\sin\beta=\frac{1}{2}\cos(\alpha-\beta)-\frac{1}{2}\cos(\alpha+\beta)$$
$$\cos\alpha\cos\beta=\frac{1}{2}\cos(\alpha-\beta)+\frac{1}{2}\cos(\alpha+\beta)$$
$$\sin\alpha\cos\beta=\frac{1}{2}\sin(\alpha+\beta)+\frac{1}{2}\sin(\alpha-\beta)$$
$$\sin\alpha+\sin\beta=2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$$
$$\sin\alpha-\sin\beta=2\cos\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$$
$$\cos\alpha+\cos\beta=2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$$
$$\cos\alpha-\cos\beta=-2\sin\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$$
$$e^{i\alpha}=\cos\alpha+i\sin\alpha\qquad \sin\alpha=\frac{e^{i\alpha}-e^{-i\alpha}}{2i}\qquad \cos\alpha=\frac{e^{i\alpha}+e^{-i\alpha}}{2}$$

---

## §9 Book Equation Summary (p.101–104)

### p.101 Equation Summary — General / Power / Newtonian / Gaussian
$$\mathrm{OPL}=nd\qquad \rho=\left(\frac{n_2-n_1}{n_2+n_1}\right)^2$$
$$n_1\sin\theta_1=n_2\sin\theta_2\qquad \sin\theta_C=\frac{n_2}{n_1}$$
$$\tau=\frac{t}{n}\qquad \omega=nu$$
$$\gamma=2\alpha\qquad d\approx\left(\frac{n-1}{n}\right)t=t-\tau$$
$$\phi=(n'-n)C=\frac{n'-n}{R}\qquad f_E=\frac{1}{\phi}=-\frac{f_F}{n}=\frac{f'_R}{n'}$$
$$z_N=\frac{f_E}{m}\qquad z'_N=-mf_E\qquad \left(\frac{z_N}{n}\right)\left(\frac{z'_N}{n'}\right)=-f_E^2$$
$$\frac{z}{n}=\frac{(1-m)}{m}f_E\qquad \frac{z'}{n'}=(1-m)f_E\qquad m=\frac{z'/n'}{z/n}=\frac{\omega}{\omega'}$$
$$\frac{n'}{z'}=\frac{n}{z}+\frac{1}{f_E}\qquad \frac{\Delta z'/n'}{\Delta z/n}=m_1m_2\qquad \bar{m}=\left(\frac{n'}{n}\right)m^2$$
$$z_{PN}=z'_{PN}=f_F+f'_R\qquad m_N=-\frac{f_F}{f'_R}=\frac{n}{n'}$$
$$\phi=\phi_1+\phi_2-\phi_1\phi_2\tau\qquad \frac{d}{n}=\frac{\phi_2}{\phi}\tau\qquad \frac{d'}{n'}=-\frac{\phi_1}{\phi}\tau$$
$$\mathit{BFD}=f'_R+d'\qquad \mathit{FFD}=f_F+d$$

### p.102 Equation Summary — Thin Lens / Afocal / Raytrace / FOV / Vignetting / DOF
$$\phi=(n-1)(C_1-C_2)\qquad L=z'-z=-\frac{(1-m)^2}{m}f_E$$
$$m=-\frac{f_{E2}}{f_{E1}}=-\frac{f_2}{f_1}\qquad \bar{m}=\frac{n'}{n}m^2\qquad \frac{\Delta z'/n'}{\Delta z/n}=m^2$$
$$n'u'=nu-y\phi\qquad \omega'=\omega-y\phi$$
$$y'=y+u't'\qquad y'=y+\omega'\tau'$$
$$\bar{u}=\tan(\theta_{1/2})\qquad H=n\bar{u}y-nu\bar{y}$$
$$\mathit{NA}\equiv n_k|\sin U_k|\approx n_k|u_k|\qquad f/\#\equiv\frac{f_E}{D_{EP}}\approx\frac{1}{2\mathit{NA}}$$
$$f/\#_W\approx(1-m)f/\#\qquad m_{\mathrm{PUPIL}}=\frac{\bar{\omega}}{\bar{\omega}'}$$
$$\text{Un: }a\ge|y|+|\bar{y}|$$
$$\text{Half: }a=|\bar{y}|\quad\text{and}\quad a\ge|y|$$
$$\text{Fully: }a\le|\bar{y}|-|y|\quad\text{and}\quad a\ge|y|$$
$$\mathit{DOF}\approx\pm B'f/\#_W\approx\pm\frac{B'}{2\mathit{NA}}$$
$$L_H=-\frac{fD}{B'}\qquad L_{\mathrm{NEAR}}\approx-\frac{L_H}{2}$$

- p.102 prints `L_NEAR≈-L_H/2`; p.36 prints `L_H/2`.

### p.103 Equation Summary — Magnifiers / Dispersion / Thin Prisms / Chromatic
$$\mathit{MP}=\frac{250\ \mathrm{mm}}{f}$$
$$\mathit{MP}=\frac{1}{m}=-\frac{f_{OBJ}}{f_{EYE}}$$
$$m_V=m_{OBJ}\mathit{MP}_{EYE}$$
$$\nu=V=\frac{n_d-1}{n_F-n_C}\qquad P=P_{d,C}=\frac{n_d-n_C}{n_F-n_C}$$
$$n=\frac{\sin\left[(\alpha-\delta_{\min})/2\right]}{\sin(\alpha/2)}$$
$$\delta\approx-(n-1)\alpha\qquad \Delta=\frac{\delta}{\nu}\qquad \varepsilon=P\Delta=P\frac{\delta}{\nu}$$
$$\frac{\alpha_1}{\delta}=\left(\frac{1}{\nu_2-\nu_1}\right)\left(\frac{\nu_1}{n_{d1}-1}\right)\qquad \frac{\alpha_2}{\delta}=-\left(\frac{1}{\nu_2-\nu_1}\right)\left(\frac{\nu_2}{n_{d2}-1}\right)$$
$$\frac{\varepsilon}{\delta}=\left(\frac{P_2-P_1}{\nu_2-\nu_1}\right)=\frac{\Delta P}{\Delta\nu}$$
$$\frac{\delta f}{f}=\frac{\delta\phi}{\phi}=\frac{1}{\nu}\qquad \mathit{TA}_{CH}=\frac{r_P}{\nu}$$
$$\frac{\phi_1}{\phi}=\frac{\nu_1}{\nu_1-\nu_2}\qquad \frac{\phi_2}{\phi}=-\frac{\nu_2}{\nu_1-\nu_2}$$
$$\frac{\delta\phi_{dC}}{\phi}=\frac{\delta f_{Cd}}{f}=\frac{\Delta P}{\Delta\nu}$$

### p.104 Equation Summary — Sag / Radiometry / Diffraction
$$s(r)\approx\frac{r^2}{2R}\qquad s(r)=\frac{Cr^2}{1+\sqrt{1-(1+\kappa)C^2r^2}}$$
$$\Omega=2\pi(1-\cos\theta_0)\qquad \Omega\approx\frac{\pi r_0^2}{d^2}\approx\pi\theta_0^2$$
$$L=\frac{M}{\pi}=\frac{\rho E}{\pi}\qquad \Phi=LA\Omega$$
$$E'=\frac{\pi L}{4(1-m)^2(f/\#)^2}=\frac{\pi L}{4(f/\#_W)^2}=\pi L(\mathit{NA})^2$$
$$H=E'\Delta T$$
$$D=2.44\lambda f/\#_W\qquad D\approx f/\#_W\ \mu\mathrm{m}\quad(\lambda=0.5\ \mu\mathrm{m})$$
$$\delta z=\pm2\lambda(f/\#)^2\qquad \delta z\approx\pm(f/\#)^2\ \mu\mathrm{m}\quad(\lambda=0.5\ \mu\mathrm{m})$$

---

## §10 Formulas Reused Later — Index

First occurrence, then later pages where the formula is reused or referenced.

| # | Formula / concept | First | Reused on | Context |
|---|---|---|---|---|
| 1 | R sign; mirror `n'=-n` | p.1 | p.4, 5, 22, 23, 83 | folded systems, Cassegrain |
| 2 | `n=c/v` | p.2 | p.62, 64 | dispersion, glass |
| 3 | `OPL=∫n ds`, `OPL=nd` | p.3 | p.71, 89 | wavefront/OPD, diffraction |
| 4 | Snell `n₁sinθ₁=n₂sinθ₂` | p.4 | p.39, 42, 57, 65, 66 | prisms, plate, TIR |
| 5 | `sinθ_C=n₂/n₁` | p.4 | p.39, 57 | TIR |
| 6 | Fresnel `ρ=((n₂−n₁)/(n₂+n₁))²` | p.4 | p.84 | surface reflectance |
| 7 | `m=h'/h` | p.6 | p.8–10, 15, 17, 27, 29, 33, 36, 44, 52, 54 | imaging |
| 8 | `φ=(n'−n)C`, `f_E=1/φ` | p.7 | p.8, 9, 13–15, 17, 20, 22, 23, 28, 43, 44, 46, 48, 68, 69, 75, 90, 94 | surface power, focal length |
| 9 | `f_F=−n/φ`, `f'_R=n'/φ` | p.7 | p.8, 9, 11, 15, 20, 90, 92 | focal lengths |
| 10 | Newton `z_N z'_N=f_F f'_R` | p.8 | p.18, 51, 101 | afocal, OTL |
| 11 | Gauss `n'/z'=n/z+1/f_E` | p.9 | p.26, 33, 35, 51, 54, 101 | pupils, depth |
| 12 | `τ=t/n`, `ω=nu` | p.9 | p.10, 13, 14, 19, 22, 42, 99 | reduced distance/angle |
| 13 | `m̄=(n'/n)m²` | p.10 | p.18, 102 | longitudinal magnification |
| 14 | nodal `z_PN=f_F+f'_R` | p.11 | p.14, 16, 34, 90 | nodal points, eye |
| 15 | reduction `φ=φ₁+φ₂−φ₁φ₂τ` | p.13 | p.15, 22, 23, 101 | two components, Cassegrain |
| 16 | thick lens `φ=(n−1)[C₁−C₂+(n−1)C₁C₂τ]` | p.14 | p.36, 60, 99 | thick lens, Fresnel, matrix |
| 17 | `BFD=f'_R+d'`, `FFD=f_F+d` | p.15 | p.20, 22, 23, 43, 44, 99 | vertex distances, objectives |
| 18 | thin lens `1/z'=1/z+1/f` | p.16 | p.27, 29, 35, 36, 43, 68, 69, 76, 77, 102 | imaging, FOV, depth, doublet |
| 19 | afocal `m=−f₂/f₁` | p.18 | p.34, 44, 46, 47, 52, 99, 102 | telescopes, zoom, double telecentric |
| 20 | paraxial `n'u'=nu−yφ` | p.19 | p.20–23, 81, 98, 102 | YNU, matrix |
| 21 | transfer `y'=y+ω'τ'` | p.19 | p.20, 22, 102 | raytrace |
| 22 | Lagrange `H=nūy−nuȳ` | p.28 | p.29, 85, 98, 102 | pupil magnification, throughput, matrix |
| 23 | `NA=n|sinU|≈n|u|`; `f/#=f_E/D_EP` | p.29 | p.34, 35, 51, 58, 88, 89, 93, 102, 104 | beams, diffraction, depth |
| 24 | `f/#_W=(1−m)f/#` | p.29 | p.35, 58, 88, 89, 104 | finite conjugates |
| 25 | vignetting `a≥|y|+|ȳ|` etc. | p.31 | p.32, 33, 39, 48, 49, 54, 102 | aperture, FOV |
| 26 | cosine-fourth `E∝cos⁴θ` | p.32 | p.85 | off-axis irradiance |
| 27 | telecentric `ȳ'=const` / `ȳ=const` | p.33 | p.34, 52 | double telecentric, object-space telecentric |
| 28 | `DOF≈±B'f/#_W` | p.35 | p.36, 95, 102 | depth of field |
| 29 | `L_H=−fD/B'` | p.36 | p.102 | hyperfocal distance |
| 30 | dihedral `γ=2α` | p.38 | p.39, 40 | prism deviation |
| 31 | plate `D,d,τ=t/n` | p.42 | p.57, 99 | light pipe, matrix |
| 32 | zoom `φ(t)`, `BFD=f−(φ₁/φ)t` | p.44 | p.14, 18, 43 | two-component zoom |
| 33 | magnifier `MP=250 mm/f` | p.45 | p.48, 51, 54, 93, 103 | eyepiece, viewfinder, microscope |
| 34 | Kepler `MP=−f_OBJ/f_EYE`, `ER=(1−m)f_EYE` | p.46 | p.47, 48, 50, 83, 103 | telescope, relay |
| 35 | field lens `d'=−f_EYE²/f_FIELD` | p.48 | p.49, 50, 53, 54, 58 | eyepiece, viewfinder, illumination |
| 36 | microscope `m_V=m_OBJ MP_EYE` | p.51 | p.52, 93, 103 | microscope |
| 37 | `ν=(n_d−1)/(n_F−n_C)` | p.62 | p.63, 64, 67, 68, 69, 103 | dispersion, achromat |
| 38 | `P=(n_d−n_C)/(n_F−n_C)` | p.62 | p.67, 69, 103 | secondary spectrum |
| 39 | `δ_MIN=α−2sin⁻¹[n sin(α/2)]` | p.65 | p.67, 103 | prism, index measurement |
| 40 | thin prism `δ=−(n−1)α` | p.66 | p.67, 103 | deviation, dispersion |
| 41 | chromatic `δf/f=1/ν` | p.68 | p.69, 103 | singlet, doublet |
| 42 | doublet `φ₁/φ=ν₁/(ν₁−ν₂)` | p.69 | p.103 | achromat |
| 43 | wavefront `W_IJK H^Iρ^Jcos^Kθ` | p.73 | p.74–81 | all monochromatic aberrations |
| 44 | Seidel `S_I..S_V` | p.81 | — | aberration theory |
| 45 | conic sag `s(r),κ` | p.82 | p.83, 104 | mirrors, aspheres |
| 46 | `M=πL` (Lambert) | p.84 | p.85, 86, 87, 104 | radiometry, photometry, blackbody |
| 47 | camera equation `E'=πL/[4(f/#_W)²]` | p.85 | p.104 | image irradiance |
| 48 | Airy `D=2.44λf/#_W` | p.88 | p.89, 93, 104 | diffraction limit, resolution |
| 49 | Rayleigh `δz=±2λ(f/#)²` | p.89 | p.104 | depth of focus |
| 50 | eye `f=1/φ≈17 mm`, `f'_R=n_Vf` | p.90 | p.91, 92 | schematic eye, refraction |
| 51 | `|MP|≤0.43D_EP`, `m_V≤230NA` | p.93 | — | empty magnification |
| 52 | matrix `R,T` | p.98 | p.99 | paraxial matrices |
| 53 | common matrices `M_C,M_A,M_F,M_N` | p.99 | — | matrix reference |
| 54 | trigonometric identities | p.100 | — | derivations |

### 10.1 Review order by later page

- **p.26–36:** p.9 Gauss, p.15 BFD/FFD, p.24 AS, p.28 H, p.29 NA/f/#, p.31 vignetting, p.33 telecentric.
- **p.44–54:** p.9 Gauss, p.16 thin lens, p.18 afocal, p.29 f/#, p.42 plate, p.45 MP, p.46 Kepler, p.48 field lens.
- **p.62–69:** p.4 Snell, p.7 φ, p.14 thin lens, p.62 ν/P, p.65 prism, p.66 thin prism, p.68 chromatic.
- **p.70–83:** p.29 f/#, p.70 pupil coordinates, p.71 wavefront slope, p.73 expansion, p.74 defocus, p.75 SA, p.77 coma, p.78 astigmatism, p.79 field curvature, p.80 distortion, p.81 Seidel, p.82 conics.
- **p.84–104:** p.28 H, p.29 NA/f/#, p.73 W, p.82 sag, p.84 Lambert, p.85 camera equation, p.88 Airy, p.90 eye.

---

## §11 Symbols

| Symbol | Meaning | Symbol | Meaning |
|---|---|---|---|
| `n, n'` | object/image index | `R` | radius of curvature (directed) |
| `C` | curvature `1/R` | `φ` | power `1/f_E` |
| `f_E` | effective focal length | `f_F, f'_R` | front/rear focal length |
| `z, z'` | Gaussian distances from P, P′ | `z_N, z'_N` | Newtonian distances from F, F′ |
| `s, s'` | vertex distances from V, V′ | `m` | transverse magnification |
| `m̄` | longitudinal magnification | `h, h'` | object/image height |
| `y, ȳ` | marginal/chief ray height | `u, ū` | marginal/chief ray angle |
| `ω, ω̄` | optical angle `nu, nū` | `H (𝒦)` | Lagrange invariant |
| `I` | optical invariant | `τ` | reduced thickness `t/n` |
| `t` | thickness/separation | `D_EP, D_XP` | entrance/exit pupil diameter |
| `a` | aperture radius | `NA` | numerical aperture |
| `f/#, f/#_W` | F-number / working F-number | `B'` | allowed blur diameter |
| `DOF` | depth of focus | `L_H` | hyperfocal distance |
| `L_O, L'_O` | object/image distance | `MP` | magnifying power |
| `m_V` | visual magnification | `ν (V)` | Abbe number |
| `P` | relative partial dispersion | `δ, δ_MIN` | prism deviation / minimum deviation |
| `α` | prism angle / dihedral angle | `Δ, ε` | prism dispersion / secondary dispersion |
| `r_P` | pupil radius | `x_P, y_P` | normalized pupil coordinates |
| `ρ, θ` | polar pupil coordinates | `H` | normalized image height |
| `W` | wavefront error | `W_IJK` | wavefront aberration coefficient |
| `ε_X, ε_Y, ε_Z` | transverse/longitudinal ray errors | `S_I..S_V` | Seidel coefficients |
| `κ` | conic constant | `Ω` | solid angle |
| `L, M, E, Φ` | radiance, exitance, irradiance, flux | `T` | temperature / transmittance |
| `D` | optical density / diameter | `SR` | Strehl ratio |
| `MTF` | modulation transfer function | `PSF` | point spread function |
| `OPL` | optical path length | `BFD, FFD` | back/front focal distance |
| `OTL` | optical tube length | `WD` | working distance |
| `ER` | eye relief | `FOB` | fractional object |

---

## §12 Page Coverage

- p.1–p.104: every page covered (p.105–106 are blank in the book).
- p.107–p.109: bibliography (no formulas).
- p.110–p.117: index (its concept-to-page entries are folded into §10).
- p.118–p.119: author biography and series description (no formulas).

> Review tip: use §10 to see which formulas recur, then work through §1–§8; for a final pass use §9 and §10 only.
