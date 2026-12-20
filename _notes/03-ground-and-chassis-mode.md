---
layout: note
title: "Mobile Antenna Design Notes #3: How to Excite a Chassis Mode"
permalink: /posts/03-ground-and-chassis-mode/
series: mobile-antenna-design
chapter: 3
summary: "How the reaction between a source current and the modal fields determines the excitation of a handset chassis mode, and why the source type should be chosen from the modal field at the feed location."
topics:
  - modal excitation
  - reaction theorem
  - J-type and M-type sources
published: true
date: 2026-08-06 11:46:44 +0900
---
<nav class="article-toc" aria-labelledby="article-toc-title" markdown="1">
<p class="article-toc__title" id="article-toc-title">On this page</p>

* TOC
{:toc}
</nav>

## 1. A Resonant Mode Is Not Enough

The previous chapter separated two questions:

1. Which characteristic modes are available near the target frequency?
2. Which modes are strongly excited by the actual feed?

A mode can have high modal significance and still contribute little to the driven current. Feed position, orientation, phase, and spatial extent determine the modal excitation coefficient.

For a handset antenna, this means that the antenna location can be as important as the local antenna shape.

---

## 2. Reading the Fundamental Chassis Mode

Return to the simplified **150 mm × 80 mm** rectangular ground. For its fundamental long-axis mode:

- surface current is strongest near the center of the long dimension;
- current is small near the two short ends;
- surface charge and fringing electric field are stronger near the ends;
- the longitudinal surface current produces a magnetic field around the current path.

The short ends, where the electric field is strong, and the center, where the current and its magnetic field are strong, call for different kinds of source. The next section gives the reason: a mode is excited through the reaction between the source current and the field of that mode.

---

## 3. Modal Excitation Is a Reaction Integral

The driven current is a weighted sum of characteristic currents, **J** = Σ α<sub>n</sub> **J**<sub>n</sub>. Each weight combines the eigenvalue term of Chapter 2 with the **modal excitation coefficient (MEC)**, V<sub>n</sub><sup>i</sup>. The superscript i marks an impressed quantity. When the feed is modeled as an impressed source acting on a fixed conducting body, the MEC is the only factor that depends on the feed.

For an impressed source current, the reciprocity theorem, also called the reaction theorem in this form, gives the MEC as a **reaction integral**: the field of the mode is integrated over the source current. For an electric source current **J**<sup>i</sup>,

<code>V<sub>n</sub><sup>i</sup> = ∫ <b>E</b><sub>n</sub> · <b>J</b><sup>i</sup> dτ</code>

and for a magnetic source current **M**<sup>i</sup>,

<code>V<sub>n</sub><sup>i</sup> = −∫ <b>H</b><sub>n</sub> · <b>M</b><sup>i</sup> dτ</code>

Here **E**<sub>n</sub> and **H**<sub>n</sub> are the electric and magnetic fields of the characteristic current **J**<sub>n</sub>, and each integral is taken over the volume of the source. Source: M.-G. Kim, Ph.D. dissertation, Hanyang University, 2020, Eqs. (9) and (10), which apply the reciprocity theorem of R. F. Harrington, *Time-Harmonic Electromagnetic Fields*.

Two statements follow, and the rest of this chapter rests on them:

- An electric source current excites a mode through the modal **electric** field at the source.
- A magnetic source current excites a mode through the modal **magnetic** field at the source.

The integrand is a dot product, and the integral runs over the whole source. Position sets the field strength, orientation sets the angle, and the source size sets how much field is collected. A scalar plot of electric- or magnetic-field magnitude shows where the integrand can be large. It is not the integral.

The source current of a real antenna element is not known in advance, because the element and the chassis are solved together. The reaction integral is a design model for choosing a source type and a location. The driven simulation gives the actual modal weights.

---

## 4. J-Type and M-Type Sources

It is convenient to name the two cases **J-type** and **M-type** sources. The established **capacitive coupling element (CCE)** and **inductive coupling element (ICE)** are their basic examples.

### J-type source: electric current in the modal E field

A J-type source is an open current path. The current flows along a conductor and ends in charge. Monopole, IFA, and PIFA elements belong here, and so does the CCE.

At a short end of the ground, the modal electric field is strong and fringes outward from the end. A source current that crosses this region parallel to the field gives a large ∫ **E**<sub>n</sub> · **J**<sup>i</sup> dτ. Only the current component along the field counts. To first order, for an inverted-L or an IFA at the end, that is the net current in the leg or legs from the ground edge out to the arm; the arm itself may run parallel to the edge. In circuit terms, this is capacitive coupling between the element and the chassis mode. The reaction integral states the same thing as a field quantity.

The coupling element may be electrically small and non-resonant. Resonant open-ended structures such as IFAs and PIFAs couple in the same way.

### M-type source: magnetic current in the modal H field

An M-type source is a closed current path or an aperture. With the e<sup>jωt</sup> time convention, a small loop carrying current I around an area A is equivalent to a magnetic current element of moment jωμIA along the loop normal, taken by the right-hand rule from the current direction. A fed slot or aperture is represented by an **equivalent magnetic surface current** along the slot.

Near the middle of a long edge, the modal surface current is at its maximum and the modal magnetic field is strong. Just outside the edge, that field is normal to the board. A loop lying in the board plane at this edge has **M**<sup>i</sup> parallel to **H**<sub>n</sub>, so −∫ **H**<sub>n</sub> · **M**<sup>i</sup> dτ is large. This is the ICE. A slot cut into the ground differs in one respect: its equivalent magnetic current lies along the slot and reacts with the tangential modal magnetic field on the board surface, so the slot must cut across the modal current.

No magnetic current flows in the loop conductor. **M**<sup>i</sup> is an equivalent source, and the electric-current form gives the same result. For a closed loop of uniform current I, the electric-current integral ∫ **E**<sub>n</sub> · **J**<sup>i</sup> dτ becomes I ∫ **E**<sub>n</sub> · d**l** taken around the loop. By Faraday’s law, this equals −jωμ I ∫ **H**<sub>n</sub> · d**S** over the loop area, that is, −jωI times the modal magnetic flux through the loop. For an ICE attached to the ground edge, the loop closes through that edge.

<figure class="technical-figure">
  <picture tabindex="0">
    <source srcset="/figures/fig3_1.svg" type="image/svg+xml" />
    <img src="/figures/fig3_1.png" alt="Two panels showing the same simplified long-axis chassis mode, each with its modal excitation integral written above it. In the first panel a J-type source, a capacitive coupling element fed across a gap at a short end, carries an electric source current parallel to the modal electric field that fringes from the ground end. In the second panel an M-type source, an inductive coupling element at the center of a long edge, has an equivalent magnetic current parallel to the modal magnetic field, which circles the ground plane and passes through the loop. Below the first panel a side view, and below the second an end view along the board, show the same arrangement with the ground plane edge-on." width="2730" height="1728" loading="lazy" />
  </picture>
  <figcaption class="figure-caption">Fig. 3-1. Reaction view of chassis-mode excitation for the same fundamental mode. (a) A J-type source at a short end: the electric source current is parallel to the modal electric field. (b) An M-type source at the center of a long edge: the equivalent magnetic current of the loop is parallel to the modal magnetic field. The drawing is conceptual and is not a simulation result.</figcaption>
</figure>

### Real elements are mixtures

A practical IFA, PIFA, loop, or slot carries both an open and a closed current component. The J-type and M-type names say which term dominates. Chapter 4 shows how reactive loading changes this mixture with almost no change to the outline.

---

## 5. End Placement and Center-Edge Placement

### Near a short end

The short-end region has strong charge and fringing electric field in the simplified mode. A J-type source is the natural starting point: an open-ended IFA or PIFA, or a CCE. The source current still needs the correct orientation and sufficient clearance.

### Near the middle of a long edge

This region is close to the surface-current maximum, where the modal magnetic field is strong. An M-type source is the natural starting point: a suitably oriented loop, ICE, or slot can couple to the local magnetic field or interrupt the chassis current path. Moving the same open-ended antenna from the short end to this location may give a good S11 after retuning but poor radiation efficiency. The modal electric field along its current is weaker there, so the coupling to the chassis mode drops and a larger share of the accepted power is lost in the element and the matching components.

This is not a rule that a PIFA belongs only at an end or that a loop belongs only at the center. It is a first-order guide for choosing the source type from the local modal fields.

---

## 6. A 900 MHz Example

For a **150 mm × 80 mm** ground and a target around **900 MHz**, the long-axis chassis mode is a reasonable first mode to inspect.

If clearance is available at a short-end corner, start with a J-type source, such as an open-ended structure or CCE, and verify that the driven current follows the long-axis chassis mode.

If clearance is available only near the middle of a long edge, evaluate an M-type source: a loop, ICE, or slot-based feed. The loop plane and slot orientation must match the local field. Do not decide from antenna name alone.

A practical sequence is:

1. Run CMA on the relevant chassis structure.
2. Select the target mode and inspect its current and fields.
3. Choose a source type and location for which the reaction integral, and therefore the modal excitation coefficient, should be large.
4. Run the driven simulation and inspect modal weighting, surface current, efficiency, and loss.
5. Repeat with the display, frame, battery, and user model included.

---

## 7. Evaluating the Driven Result

Surface-current plots are useful, but they should be read with other quantities:

- modal weighting coefficient (MWC) or modal expansion coefficient, when available;
- accepted power and dissipated power;
- radiation efficiency and total efficiency;
- current on the frame, shield cans, and lossy components;
- sensitivity to hand loading and mechanical tolerance.

A current distribution that resembles the target characteristic current is a good sign. It is not sufficient by itself. Loss and unwanted modes can still limit the result.

---

## Key Message

> First identify the chassis mode. Then match the source to the modal field at the available location: an electric (J-type) source where the modal electric field is strong, and a magnetic (M-type) source where the modal magnetic field is strong.

---

## Next Chapter Preview

Chapter 4 shows how geometry and reactive loading can change the antenna current distribution, and with it the mixture of J-type and M-type excitation, even when the basic antenna outline remains similar.
