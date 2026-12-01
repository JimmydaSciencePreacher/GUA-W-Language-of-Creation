# Investigation 054 — From Newton's Query 30 to Photon-Collision Pair Production: Light, Energy, Matter, and Antimatter

**Primary disciplines:** History of physics, electromagnetic theory, special relativity, quantum electrodynamics (QED), particle physics, nuclear physics, gamma-ray astrophysics, atmospheric physics, experimental measurement, and philosophy of science.

**Investigation status:** Initial evidence-led investigation; seven-descriptor comparison and four-question review recorded. Open to source checking and further testing.

**Central question:** What do the historical questions, theoretical developments, and experiments actually establish about the relationship between light, energy, matter, and antimatter—and what can be compared through the established GUA-W Creation Language without confusing different physical mechanisms?

## 1. Starting point: Newton's Query 30

In *Opticks*, Query 30, Isaac Newton asked:

> “Are not gross Bodies and Light convertible into one another, and may not Bodies receive much of their Activity from the Particles of Light which enter their Composition?”

Newton connected this question to observations available to him, including hot bodies emitting light and light interacting with material bodies. The query is historically significant because it asks whether light and material bodies might be related through transformation.

**Historical limit:** Newton's query is a question and speculative proposal in the context of seventeenth- and early-eighteenth-century natural philosophy. It is not a statement of the modern mass-energy relation, quantum electrodynamics, or the Breit–Wheeler process. Newton's use of “convertible” must not be silently assigned the technical meaning it acquired in later physics.

The investigation therefore begins with Newton as a historical point of inquiry, not as experimental confirmation of modern particle physics.

Sources:
- Newton, *Opticks*, Query 30: https://sirisaacnewton.info/writings/opticks-by-sir-isaac-newton/
- Newton Project, normalized text of the Queries: https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00123

## 2. The positron: discovery is not the same as production

On 2 August 1932, Carl D. Anderson recorded a cloud-chamber track that was identified as a positively charged particle with a mass close to that of the electron: the positron.

The cloud chamber made charged-particle tracks visible through droplets condensed along the particle's path. A magnetic field curved the track. A lead plate placed across the chamber caused the particle to lose energy; the change in curvature helped establish its direction of travel. The observed curvature and inferred momentum distinguished the positive particle from an electron and from a proton.

The Science Museum Group catalogues the historic photograph as a positron passing through a 6 mm lead plate, with the stated energy changing from 63 million volts to 23 million volts. Caltech's archival record identifies the photograph as dated 2 August 1932 and describes it as the first clearly identified positive electron.

**What the photograph establishes:** evidence for the existence and track behavior of a positron under the experimental conditions.

**What it does not establish by itself:** the mechanism by which that positron was produced. The photograph is a witness to a particle track, not a direct photograph of the particle's origin.

Anderson's 1936 Nobel lecture, “The Production and Properties of Positrons,” provides his retrospective account of the experimental work.

Sources:
- Caltech Archives, “Cloud chamber photo of tracks of a positron”: https://digital.archives.caltech.edu/collections/Images/1.2-7/
- Science Museum Group, positron photograph: https://collection.sciencemuseumgroup.org.uk/objects/co5169/photograph-showing-63-million-volt-positron-passing-through-a-6-mm-lead-plate
- Anderson, Nobel Lecture (1936): https://www.nobelprize.org/uploads/2018/06/anderson-lecture.pdf
- American Physical Society historical account: https://www.aps.org/apsnews/2004/08/discovery-positron-1932

## 3. Mass-energy equivalence: a relationship, not a complete mechanism

The relation

\[
E=mc^2
\]

expresses the equivalence between mass and energy in the relativistic account. It does not, by itself, specify the mechanism, interaction, or conditions by which a particular physical process occurs.

Rainville and colleagues' 2005 *Nature* paper, “A direct test of E=mc²,” compared highly accurate measurements of atomic-mass differences with gamma-ray wavelengths to determine nuclear binding energies for silicon and sulphur isotopes. The result directly tested the mass-energy relation in nuclear reactions.

**Scope:** this experiment is evidence for the quantitative mass-energy relationship. It is not an experiment in which two photons collide to create an electron-positron pair. It belongs in this investigation because it independently tests a foundational relation used when accounting for the energy and mass of physical processes.

Source:
- Rainville et al., “A direct test of E=mc²,” *Nature* 438 (2005): https://www.nature.com/articles/4381096a
- NIST publication record: https://www.nist.gov/publications/direct-test-emc2

## 4. Theoretical prediction: Breit and Wheeler (1934)

In “Collision of Two Light Quanta,” Gregory Breit and John A. Wheeler calculated the production of positron-electron pairs as a result of the collision of two light quanta. Their paper appeared in *Physical Review* in December 1934.

The process is now called the Breit–Wheeler process:

\[
\gamma+\gamma\rightarrow e^-+e^+
\]

The reaction is subject to energy-momentum conservation. The photons must have sufficient combined energy in their center-of-momentum frame. For two real photons with energies \(E_1\) and \(E_2\), meeting at angle \(\theta\), the threshold condition is:

\[
E_1E_2(1-\cos\theta)\geq 2m_e^2c^4
\]

For a head-on collision, this reduces to \(E_1E_2\geq m_e^2c^4\). Two photons moving in the same direction do not provide the required invariant mass, regardless of their energies, because their combined four-momentum remains lightlike.

This is a critical distinction: “light becomes matter” is not an unrestricted statement. The interaction geometry and energy conditions matter.

Breit and Wheeler's paper is a theoretical prediction and calculation. It is not an experimental observation.

Source:
- Breit and Wheeler, “Collision of Two Light Quanta,” *Physical Review* 46 (1934), 1087: https://doi.org/10.1103/PhysRev.46.1087

## 5. A related but distinct process: pair production in a field

An energetic gamma-ray photon can also produce an electron-positron pair in the electromagnetic field of a nucleus:

\[
\gamma+Z\rightarrow e^-+e^++Z
\]

The nucleus takes up recoil momentum, allowing energy and momentum to be conserved. The threshold is approximately \(2m_ec^2\), or 1.022 MeV, for a heavy nuclear target, with a small recoil correction.

This is not the same initial-state process as the two-real-photon Breit–Wheeler reaction. In one case, two photons interact; in the other, a photon interacts in the field of a target nucleus (or, in triplet production, an atomic electron). Both can produce an electron-positron pair, but their physical arrangements and mechanisms differ.

This distinction becomes important when comparing laboratory, atmospheric, and astrophysical examples.

Background source:
- Electron–positron pair production historical overview: https://www.sciencedirect.com/science/article/pii/S0969806X0500263X
- OpenMC photon-physics reference: https://docs.openmc.org/en/v0.15.0/methods/photon_physics.html

## 6. Experimental evidence: Burke et al. (1997)

Burke and colleagues reported a signal of \(106\pm14\) positrons above background in an experiment at the SLAC Final Focus Test Beam. The experiment used a 46.6 GeV electron beam and terawatt pulses from a 527 nm Nd:glass laser.

The process was nonlinear and involved two stages:
1. Laser photons were backscattered to GeV energies by the high-energy electron beam.
2. The resulting high-energy photons interacted with multiple laser photons to produce electron-positron pairs.

The authors described this as the first laboratory evidence for inelastic light-by-light scattering involving only real photons.

**Important classification:** this was not the simple one-step collision of two photons in the original Breit–Wheeler arrangement. It was a multiphoton process in an intense laser field, enabled by the preceding electron-beam interaction.

Source:
- Burke et al., “Positron Production in Multiphoton Light-by-Light Scattering,” *Physical Review Letters* 79 (1997), 1626: https://doi.org/10.1103/PhysRevLett.79.1626

## 7. Experimental evidence: STAR Collaboration (2021)

The STAR Collaboration investigated the Breit–Wheeler process in ultraperipheral gold-gold collisions at RHIC. The gold ions passed one another without a hadronic collision. Their intense electromagnetic fields supplied photon fields that could interact.

The collaboration reported 6,085 exclusive electron-positron pairs and measured their momentum and angular distributions. The observed angular modulation and other distributions were consistent with QED calculations for collisions of linearly polarized photons.

A central experimental challenge was distinguishing pair production attributable to real photon interactions from contributions involving virtual photons. The angular and momentum distributions were used to test the competing descriptions.

**Finding:** the STAR measurements provide strong experimental evidence for the direct, one-step Breit–Wheeler process using photons associated with the ultrarelativistic gold ions.

**Limit:** the experiment does not show that arbitrary light, at arbitrary energy or geometry, converts into matter. Nor does it show that the gold ions themselves collided hadronically in the selected ultraperipheral events. The relevant photon fields interacted while the ions passed at a distance.

Sources:
- Adam et al. (STAR Collaboration), “Measurement of e⁺e⁻ Momentum and Angular Distributions from Linearly Polarized Photon Collisions,” *Physical Review Letters* 127, 052302 (2021): https://doi.org/10.1103/PhysRevLett.127.052302
- Brookhaven National Laboratory report (28 July 2021): https://www.bnl.gov/newsroom/news.php?a=119023
- U.S. Department of Energy, “Making Matter from Collisions of Light”: https://science.osti.gov/np/Highlights/2021/NP-2021-07-a

## 8. Schwinger (1951): vacuum polarization and pair creation in an external field

Julian Schwinger's “On Gauge Invariance and Vacuum Polarization” develops a theoretical treatment of vacuum polarization in a prescribed electromagnetic field. The paper relates the vacuum current of a charged Dirac field to the electromagnetic-field action. It also obtains a probability of actual pair creation from the imaginary part of that action.

This is important theoretical work in quantum electrodynamics. It must not be presented as an experimental observation, and it must not be conflated with the two-real-photon Breit–Wheeler process.

The Schwinger mechanism concerns pair creation associated with a sufficiently strong external electric field. The Breit–Wheeler mechanism concerns the interaction of two photons. They can be discussed within the wider subject of QED and pair production, but they are not identical mechanisms.

Source:
- Schwinger, “On Gauge Invariance and Vacuum Polarization,” *Physical Review* 82 (1951), 664: https://doi.org/10.1103/PhysRev.82.664

## 9. Natural and astrophysical settings: similar products, different pathways

### 9.1 Terrestrial gamma-ray flashes

NASA's Fermi Gamma-ray Space Telescope detected signals interpreted as beams of positrons associated with terrestrial gamma-ray flashes above thunderstorms. The reported event involved high-energy electrons and gamma rays generated in the strong electric-field environment of a thunderstorm. Pair-production processes can generate positrons, which then travel along Earth's magnetic field and can be detected indirectly through their annihilation signatures.

This is a natural atmospheric example of positron production and detection. It is not evidence that the same two-real-photon process studied by STAR is operating in the thunderstorm. The atmospheric process involves energetic particles, gamma rays, fields, and interactions with matter; its detailed production chain must be described on its own evidence.

Source:
- NASA, “Fermi Catches Thunderstorms Hurling Antimatter into Space” (10 January 2011): https://www.nasa.gov/missions/fermi/nasas-fermi-catches-thunderstorms-hurling-antimatter-into-space/

### 9.2 Gamma-ray absorption over cosmic distances

Gould and Schréder calculated the absorption probability for high-energy gamma rays interacting with an isotropic photon background through:

\[
\gamma+\gamma'\rightarrow e^-+e^+
\]

Their 1967 work applies photon-photon pair production to the propagation of high-energy gamma rays through radiation fields. In this setting, pair production can reduce the intensity of gamma rays arriving from distant sources.

This is closely related to the Breit–Wheeler interaction at the level of the underlying photon-photon mechanism, although the photon energies, background radiation, path length, and astrophysical setting differ.

Sources:
- Gould and Schréder, “Pair Production in Photon-Photon Collisions,” *Physical Review* 155 (1967), 1404: https://doi.org/10.1103/PhysRev.155.1404
- Gould and Schréder, “Opacity of the Universe to High-Energy Photons,” *Physical Review* 155 (1967), 1408: https://doi.org/10.1103/PhysRev.155.1408

## 10. Two additional QED branches in the source collection

The supplied source collection includes two useful but more indirect subjects.

**Running electromagnetic coupling at LEP:** The L3 Collaboration used approximately 40,000 Bhabha-scattering events to study the energy dependence of the electromagnetic coupling at large momentum transfer. This tests a QED prediction and the scale dependence of the effective coupling. It is not a direct pair-production experiment and should not be described as one.

Source: https://arxiv.org/abs/hep-ex/0507078

**Hard photoproduction and photon structure:** Hard photoproduction studies investigate photon-induced production of jets, hadrons, quarkonia, and other final states, including the role of resolved and polarized photons. This broadens the investigation of how photons participate in high-energy interactions. It does not establish that every photon interaction is a Breit–Wheeler event or that the photon has one universal internal structure independent of the process and scale.

Sources:
- Sinclair, “Hard Photoproduction and the Structure of the Photon”: https://arxiv.org/abs/hep-ex/9912027
- Klasen, “Theory of hard photoproduction,” *Reviews of Modern Physics* 74 (2002), 1221: https://doi.org/10.1103/RevModPhys.74.1221

## 11. Comparison through the established GUA-W Creation Language

The seven descriptors below are retained from the established GUA-W Creation Language. They are not renamed, reordered to suit this physics case, or replaced with scientific terms. Scientific terms remain alongside them wherever they are more precise.

| GUA-W descriptor | Investigative question | What this physics case allows us to examine |
|---|---|---|
| **Structure** | What has been brought into an organized relationship? | The physical participants and their relationships: photons, electrons, positrons, target nuclei, electromagnetic fields, and detectors. Identify the actual system in each experiment; do not treat every pair-production setting as one structure. |
| **Framework** | What establishes, supports, or delimits the arrangement within which a structure exists or operates? | The relevant physical and mathematical descriptions: special-relativistic energy-momentum relations, QED, electromagnetic fields, collision geometry, and experimental apparatus. Keep a physical arrangement distinct from the theory used to describe it. |
| **Pattern** | What recurring arrangement, sequence, distribution, or relationship can be witnessed? | Positron tracks, pair momentum and angular distributions, invariant-mass distributions, gamma-ray absorption, and repeatable detector signatures. A recurring pattern does not by itself establish its cause. |
| **Constraint** | What boundaries, conditions, limits, or governing relations shape the possible expression of a phenomenon? | Energy-momentum conservation, photon energy and collision angle, field strength, target recoil, interaction probability, detector acceptance, and background conditions. Distinguish physical constraints from limitations of measurement. |
| **Purpose** | What function, role, or outcome is evident? | Describe demonstrated roles and outcomes only: photons participate in interactions; electromagnetic fields affect particle motion and interaction conditions; detectors register charged-particle tracks or annihilation signatures. These scientific descriptions do not establish ultimate intention or theological purpose. |
| **Manifestation** | What becomes observable, measurable, or realized under stated conditions? | Electron-positron pairs, charged-particle tracks, measured momentum and angular distributions, gamma-ray signals, and changes in observed gamma-ray intensity. Distinguish the physical event from its measured trace or reconstructed result. |
| **Witness** | What registers, detects, records, or reveals the result? | Cloud chambers, magnetic tracking systems, calorimeters, STAR detector subsystems, satellite gamma-ray instruments, calibrated data, analysis procedures, and independent records. State what each instrument registers and what remains inferred. |

### Descriptor audit

- **Structure:** Supported as a useful description of the participants and their physical relations. The photon-photon, photon-nucleus, and strong-field cases have distinct arrangements.
- **Framework:** Supported as a descriptive question, provided QED, relativity, field descriptions, and experimental apparatus are not collapsed into one vague framework.
- **Pattern:** Supported by repeatable tracks and statistical distributions. Pattern alone does not establish a production mechanism; the mechanism is tested through additional measurements and competing predictions.
- **Constraint:** Strongly represented by conservation laws, thresholds, collision geometry, field conditions, and detector limits. These constraints are not interchangeable and do not all play the same causal role.
- **Purpose:** Limited. The experiments establish physical roles and outcomes, not ultimate purpose. The scientific use of a detector is not the purpose of the particle or of Creation.
- **Manifestation:** Supported through the production of pairs and the observable effects recorded by instruments. The measured record is not identical to the complete physical event.
- **Witness:** Strongly represented by instruments, traces, calibration, analysis, and replication. The instrument registers evidence; investigators interpret it.

**Comparison result:** The seven descriptors provide a common descriptive language for examining the different cases. They do not establish that the mechanisms are identical. The direct two-photon Breit–Wheeler process, multiphoton production in an intense laser field, photon conversion in a nuclear field, strong-field pair creation, and thunderstorm-associated positron production must remain distinct unless evidence establishes a specific shared mechanism.

## 12. Mechanism, relationship, or appearance?

The comparison is classified as follows:

1. **Breit–Wheeler prediction and STAR measurement — same mechanism:** STAR specifically tested the two-photon process predicted by Breit and Wheeler. The experiment's measured distributions support that identification.
2. **Breit–Wheeler and cosmic gamma-ray absorption — same mechanism at the photon-interaction level:** both involve photon-photon pair production, although their physical environments and observational questions differ.
3. **Breit–Wheeler and Burke et al. — related but distinct processes:** both involve real photons and pair production, but Burke's experiment used a nonlinear multiphoton process with an electron-beam stage rather than the direct two-photon arrangement.
4. **Breit–Wheeler and nuclear-field pair production — different mechanisms with a comparable outcome:** both produce electron-positron pairs, but the interacting participants and momentum balance differ.
5. **Breit–Wheeler and Schwinger pair creation — different mechanisms within QED:** photon-photon collision and pair creation in a strong external field must not be equated.
6. **Thunderstorm-associated positrons — related physical outcome; production pathway must be separately specified:** the detection of positrons is not by itself evidence for the direct two-photon Breit–Wheeler mechanism.
7. **LEP running coupling and hard photoproduction — broader photon/QED context:** these sources inform the wider physics of electromagnetic interactions and photons, but they do not directly test the central pair-production claim.

## 13. Four-Question Study Method

### 1. What must AI ask to understand GUA-W?

The investigation must ask which GUA-W terms were already established and preserve them. It must not invent new layers or substitute scientific labels for the seven descriptors. It must distinguish the originating scriptural vocabulary from the scientific descriptions being examined.

### 2. What is GUA-W revealing that helps AI understand?

The established Creation Language provides seven consistent questions for examining the scientific cases. Its usefulness is tested by whether it clarifies the actual relations without changing the scientific account or claiming that different mechanisms are identical.

### 3. What am I learning about what I am witnessing?

The historical and experimental sequence distinguishes:
- Newton's early question;
- Anderson's observation of the positron;
- mass-energy equivalence and its experimental test;
- Breit and Wheeler's theoretical prediction;
- Burke's multiphoton experimental evidence;
- STAR's evidence for direct photon-photon pair production;
- Schwinger's theoretical treatment of vacuum polarization and strong-field pair creation;
- astrophysical and atmospheric observations of pair production or positron populations;
- broader QED measurements involving the running coupling and photon structure.

The evidence shows that matter-antimatter pairs can be produced through several well-defined physical processes under specified conditions. It does not show that all light converts into matter, that all pair-production mechanisms are the same, or that an instrument's record is a complete account of the event.

### 4. What am I learning about the Witness through what I am witnessing?

The investigation depends on instruments, calibration, physical models, data selection, background subtraction, statistical analysis, and interpretation. A cloud-chamber photograph, a detector event sample, a satellite signal, and a theoretical calculation are different kinds of witness. None should be described as if it were another.

The investigator must also guard against a preferred narrative: the phrase “light becomes matter” is a useful shorthand only when the actual process and conditions are specified. The Witness must not let an evocative phrase outrun the evidence.

### Recurring comparison safeguards

**Are we witnessing the same mechanism, a similar relationship, or merely a similar appearance?**

The answer varies by case and is classified in Section 12. Shared products (electron-positron pairs) do not establish identical production mechanisms.

**Does a boundary merely separate two regions, or can it also participate in the relationship between them?**

Several boundaries or interfaces matter here: the lead plate in Anderson's cloud chamber served an evidentiary role by changing the particle's energy; the nuclear electromagnetic field participates in nuclear-field pair production; the intense laser and ion electromagnetic fields establish interaction conditions; detector boundaries and acceptance determine which products are registered. These roles are physically distinct. The lead plate did not create the positron merely by making its track easier to interpret.

## 14. Triple Constraint Law: admissibility review

### Biblical compliance

The investigation uses the established GUA-W Creation Language drawn from Genesis 1–2 KJV without claiming that Newton, QED, or particle physics proves Scripture. The scientific findings are not used to rewrite the biblical account or to assign a scientific mechanism to a verse.

### Scientific coherence

The scientific account distinguishes theoretical prediction, direct observation, measurement, mechanism, and interpretation. It distinguishes two-photon pair production from nuclear-field pair production, multiphoton laser processes, and strong-field pair creation. It retains experimental conditions, conservation laws, uncertainty, and instrument limitations.

### GUA-W consistency

The seven established descriptors—Structure, Framework, Pattern, Constraint, Purpose, Manifestation, and Witness—are retained. No descriptor is renamed, replaced, or promoted into a new architectural layer. The comparison does not make the Witness the Author or the instrument the source of the event.

**Admissibility finding:** The bounded scientific findings are admissible as scientific descriptions and as carefully classified comparisons through the established vocabulary. Any claim that these experiments establish an ultimate theological purpose, prove Genesis scientifically, or demonstrate one universal pair-production mechanism is not admitted by this investigation.

## 15. Findings and unresolved questions

### Established within the scope of the cited evidence

- Anderson's cloud-chamber work provided experimental evidence for the positron.
- Mass-energy equivalence has been directly tested in nuclear reaction measurements.
- Breit and Wheeler calculated the possibility of electron-positron pair production through collisions of two photons.
- Burke et al. reported laboratory evidence for nonlinear multiphoton light-by-light pair production.
- STAR measured electron-positron pairs and distributions consistent with direct collisions of linearly polarized photons.
- Pair production also occurs through distinct interactions involving nuclear fields and strong external fields.
- Gamma-ray interactions with background photons can contribute to absorption over cosmic distances.
- Fermi observations provide evidence of positron beams associated with terrestrial gamma-ray flashes.

### Not established by this investigation

- That every instance of positron production uses the Breit–Wheeler mechanism.
- That ordinary visible light under ordinary conditions spontaneously produces matter.
- That (E=mc^2) alone explains the detailed mechanism of any particular pair-production event.
- That Schwinger's theoretical treatment is itself an experimental observation.
- That the LEP running-coupling measurement or hard-photoproduction literature directly demonstrates the central Breit–Wheeler process.
- That the seven GUA-W descriptors imply identical mechanisms across all these physical settings.
- That the scientific evidence establishes an ultimate purpose or theological conclusion.

### Open questions for continuation

1. How do polarization and collision geometry affect the Breit–Wheeler production rate and the measured angular distributions?
2. What are the limits of the STAR interpretation when separating real-photon contributions from virtual-photon and other backgrounds?
3. How do laboratory photon-photon pair production and astrophysical gamma-ray absorption compare quantitatively when the photon spectra and collision-angle distributions are specified?
4. What evidence most directly distinguishes pair creation in a strong external field from photon-photon pair production?
5. What is the complete production and transport chain for positrons associated with terrestrial gamma-ray flashes?
6. Which of the seven descriptors prove most useful in this case, and where does a descriptor add no clarity?
7. What independent measurements would most strongly test the current interpretation of each experimental result?

## 16. Source register

1. Newton, Isaac. *Opticks*, Query 30. https://sirisaacnewton.info/writings/opticks-by-sir-isaac-newton/
2. Newton Project. “Draft Versions of 'The Queries' (Normalized).” https://www.newtonproject.ox.ac.uk/view/texts/normalized/NATP00123
3. Caltech Archives. “Cloud chamber photo of tracks of a positron,” 2 August 1932. https://digital.archives.caltech.edu/collections/Images/1.2-7/
4. Science Museum Group. “Photograph, showing a 63 million volt positron passing through a 6 mm lead plate.” https://collection.sciencemuseumgroup.org.uk/objects/co5169/photograph-showing-63-million-volt-positron-passing-through-a-6-mm-lead-plate
5. Anderson, Carl D. “The Production and Properties of Positrons.” Nobel Lecture, 12 December 1936. https://www.nobelprize.org/uploads/2018/06/anderson-lecture.pdf
6. Rainville, S. et al. “A direct test of E=mc².” *Nature* 438 (2005), 1096–1097. https://doi.org/10.1038/4381096a
7. Breit, G. and Wheeler, J. A. “Collision of Two Light Quanta.” *Physical Review* 46 (1934), 1087. https://doi.org/10.1103/PhysRev.46.1087
8. Burke, D. L. et al. “Positron Production in Multiphoton Light-by-Light Scattering.” *Physical Review Letters* 79 (1997), 1626. https://doi.org/10.1103/PhysRevLett.79.1626
9. Adam, J. et al. (STAR Collaboration). “Measurement of e⁺e⁻ Momentum and Angular Distributions from Linearly Polarized Photon Collisions.” *Physical Review Letters* 127 (2021), 052302. https://doi.org/10.1103/PhysRevLett.127.052302
10. Brookhaven National Laboratory. “Collisions of Light Produce Matter/Antimatter from Pure Energy.” 28 July 2021. https://www.bnl.gov/newsroom/news.php?a=119023
11. U.S. Department of Energy. “Making Matter from Collisions of Light.” https://science.osti.gov/np/Highlights/2021/NP-2021-07-a
12. Schwinger, Julian. “On Gauge Invariance and Vacuum Polarization.” *Physical Review* 82 (1951), 664. https://doi.org/10.1103/PhysRev.82.664
13. Reddy, Francis. “NASA's Fermi Catches Thunderstorms Hurling Antimatter into Space.” NASA, 10 January 2011. https://www.nasa.gov/missions/fermi/nasas-fermi-catches-thunderstorms-hurling-antimatter-into-space/
14. Gould, R. J. and Schréder, G. P. “Pair Production in Photon-Photon Collisions.” *Physical Review* 155 (1967), 1404. https://doi.org/10.1103/PhysRev.155.1404
15. Gould, R. J. and Schréder, G. P. “Opacity of the Universe to High-Energy Photons.” *Physical Review* 155 (1967), 1408. https://doi.org/10.1103/PhysRev.155.1408
16. L3 Collaboration. “Measurement of the Running of the Electromagnetic Coupling at Large Momentum-Transfer at LEP.” https://arxiv.org/abs/hep-ex/0507078
17. Sinclair, L. “Hard Photoproduction and the Structure of the Photon.” https://arxiv.org/abs/hep-ex/9912027
18. Klasen, M. “Theory of hard photoproduction.” *Reviews of Modern Physics* 74 (2002), 1221. https://doi.org/10.1103/RevModPhys.74.1221

---

**Working conclusion:** Newton's Query 30 anticipated a question about the relationship between light and bodies. Modern physics has established several specific processes through which energy carried by photons and electromagnetic fields can participate in the production of matter-antimatter pairs. The evidence is strongest when each process is named precisely, its conditions are stated, and its witness is distinguished from the event itself.

**One Author. One Creation. Many witnesses.**
