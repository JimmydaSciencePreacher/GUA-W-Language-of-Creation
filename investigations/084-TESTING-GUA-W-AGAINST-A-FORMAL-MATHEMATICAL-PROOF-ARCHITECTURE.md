# Investigation 084 — Testing GUA-W Against a Formal Mathematical Proof Architecture

**Disciplines:** Mathematical logic, analytic number theory, formal proof verification, Lean theorem proving, automorphic representation theory, dependency analysis, epistemology, and research methodology.

**Initiating question:** Does the GUA-W descriptive grammar help an investigator understand a large formal mathematical proof architecture more accurately, or does it merely rename mathematical objects and relationships?

**Test subject:** The Lean formalization of the Riemann Hypothesis in `tamnd/riemann-lean`, pinned in the preceding New Witness investigations to source revision `54f24d40f22dda515b978dfacfb3164991d30317`.

**Primary companion record:** [The New Witness, 042-RH-24 — The Complete Dependency Map](https://github.com/JimmydaSciencePreacher/The-New-Witness/blob/main/INVESTIGATION-042-RIEMANN-HYPOTHESIS-LEAN-EXAMINATION-24.md).

**Scope:** This is an independent methodological test of GUA-W against an already examined formal proof architecture. It is not a proof of the Riemann Hypothesis, not a Lean verification report, and not a claim that mathematical proof mechanisms are identical to physical or theological mechanisms.

---

## 1. Why this is a demanding test

A formal proof is a useful test subject because its components and dependencies are explicit enough to inspect. The architecture includes:

- a theorem statement;
- definitions and hypotheses;
- intermediate propositions and structures;
- constructions and proof terms;
- imported theorem packages;
- a dependency relation;
- a specified proof assistant and kernel;
- build and verification procedures.

This gives GUA-W an opportunity to clarify a complex system whose own technical vocabulary must remain intact.

The test is not whether every GUA-W descriptor can be attached to every Lean object. The test is whether the vocabulary helps us ask better questions, preserve distinctions, identify missing evidence, and avoid confusing the written architecture with its verification.

The repository's governing safeguard applies: the common language is an investigative grammar for comparison, not a claim of identical mechanisms.

## 2. The mathematical architecture being examined

The prior source-level investigations reconstruct this principal route:

```
RiemannHypothesis
       ↑
EveryCharacter
       ↑
Automorphic window / VWin
       ↑
Galois representation row / Row0b
       ↑
Theta-lift existence / TLiftK
       ↑
Rallis-based nonvanishing
       ↑
Weil representation, doubling, Poisson,
Eisenstein and Siegel–Weil machinery
```

A parallel geometric branch contributes a geometric realization input. Further outer packages include crystalline and representation-theoretic inputs, local-global compatibility, finite-field character results, and automorphic data.

The top-level theorem is obtained by first proving right-half-plane nonvanishing for every Dirichlet character, with the stated trivial-character exception at (s=1), and then specializing to the zeta function and applying the functional equation.

This is a map of the inspected source-level architecture. It must not be read as evidence that the pinned Lean project has passed its full build, transitive axiom audit, or independent kernel replay. The companion verification record 042-RH-23 explicitly leaves those checks outstanding.

## 3. Apply the seven GUA-W descriptors without forcing them

The descriptors are working questions. They are not seven mandatory mathematical ingredients and do not replace the language of formal logic.

| GUA-W descriptor | Question applied to the Lean architecture | What the case actually provides |
|---|---|---|
| **Structure** | What is arranged in an organized relationship? | The theorem/dependency graph: declarations, definitions, structures, proof terms, and directed dependencies. |
| **Framework** | What establishes or delimits the arrangement? | Lean's type theory and elaboration environment, imported libraries, pinned source/toolchain revisions, and the mathematical hypotheses under which each theorem applies. These are different kinds of framework and must be named separately. |
| **Pattern** | What recurring arrangement or sequence can be witnessed? | Repeated construction of theorem packages from lower-level results, followed by composition into higher-level results; also repeated local-to-global and analytic-to-representation-theoretic transitions. These are patterns in proof organization, not evidence of one universal mathematical mechanism. |
| **Constraint** | What limits the possible construction or application? | Explicit hypotheses, dimension bounds, integrability and convergence conditions, compactness/support requirements, character restrictions, and the formal types required by theorem applications. |
| **Purpose** | What function or outcome is evident? | The declared mathematical target of each theorem and the role of a lemma or construction in reaching it. This is proof-relative function, not an inference about ultimate intention or metaphysical purpose. |
| **Manifestation** | What becomes observable or realized? | At source level: theorem declarations, proof terms, and explicit constructions. At execution level: compiler/build output, axiom reports, and checker results. These evidence levels must not be merged. |
| **Witness** | What registers or establishes the result? | Source files, theorem declarations, Lean's elaborator and kernel, reproducible build logs, transitive axiom output, independent checker output, and human mathematical review. Each witness has a defined scope and limitation. |

### 3.1 Structure is not the same as truth

A dependency graph can show that a theorem is used to construct another theorem. It does not, by itself, show that the source compiles or that the resulting theorem has an acceptable transitive axiom set.

The graph is evidence of architecture. Compilation and kernel checking answer different questions.

### 3.2 Framework has several distinct meanings here

It would be imprecise to call all of the following simply “the framework”:

- the mathematical hypotheses of a theorem;
- the Lean type system;
- the imported Mathlib and project libraries;
- the pinned toolchain and source revision;
- the build environment.

They constrain different things. The mathematical hypotheses constrain theorem applicability; the type system constrains well-formed declarations; imports provide referenced declarations; the pinned environment controls reproducibility.

GUA-W is useful only if it makes these differences more visible, not less.

### 3.3 Purpose must be used narrowly

A theorem has a mathematical statement and a role in a proof. A local lemma may provide a bound, a transformation law, or a nonvanishing fact required downstream.

Calling that role “purpose” is acceptable only as a description of its function within the proof architecture. It does not establish a designer's intention, an ultimate purpose of mathematics, or a theological conclusion.

## 4. Apply the Four-Question Study Method

### Question 1 — What must AI ask to understand GUA-W?

- Which mathematical objects are actually defined?
- Which declarations are propositions, which are data structures, and which are functions or proof terms?
- Which arrows in the dependency map are theorem applications, and which are conceptual summaries?
- Which hypotheses are necessary at each theorem boundary?
- Which imported packages are inside the transitive dependency closure of the final theorem?
- What evidence distinguishes a source-level proof term from a compiled and kernel-checked artifact?
- Where does the GUA-W vocabulary clarify the architecture, and where does ordinary mathematical terminology already do the job better?

**Finding:** The most important question is not “Which descriptor fits this object?” It is “What exact mathematical or evidential relationship does this descriptor help us distinguish?”

### Question 2 — What is GUA-W revealing that helps AI understand?

The seven descriptors encourage the investigator to inspect arrangement, governing conditions, recurring relationships, limits, function, observable realization, and the instruments or records that witness the result.

In this case, the most useful distinction is between:

1. the mathematical dependency architecture;
2. the source-level construction of proof terms;
3. the execution and verification evidence.

The framework helps prevent a common category error: treating a well-described proof architecture as though it were already a fully verified build.

This finding does not require adding a new GUA-W layer. It is an application of the existing vocabulary and evidence discipline.

### Question 3 — What am I learning about what I am witnessing?

The formalization is not a short analytic proof written directly in terms of the zeta function. Its inspected architecture reaches the RH endpoint through universal Dirichlet L-function nonvanishing, an automorphic window, a Galois representation row, a theta-lift existence theorem, and a substantial analytic and representation-theoretic foundation.

The Rallis-based theta-lift branch is itself a chain of constructions and estimates. The nonvanishing argument uses local bump functions, coefficient support, a strict tail estimate, a Schur-step identity, and the Rallis pairing. A parallel geometric branch and further arithmetic theorem packages support the Galois row.

The source-level investigations also show why package boundaries matter: a theorem may be explicitly constructed at one level while depending on a broad set of imported theorem results beneath it.

The final verification status remains separate. The prior record reports that the pinned full build, actual transitive axiom report, and independent kernel replay have not been established.

### Question 4 — What am I learning about the Witness through what I am witnessing?

The investigator can mistake a readable dependency map for a verified proof. The investigator can also mistake a successful narrow CI check for a full build, or mistake an explicit proof term at one package boundary for a completed audit of every transitive dependency.

The Witness must therefore identify:

- which source revision was inspected;
- which files were read directly;
- which claims are inherited from prior records;
- which claims were executed or independently checked;
- what each tool can and cannot establish;
- which questions remain open.

The investigator is not outside the system of evidence. The investigator's selection of files, interpretation of theorem names, and construction of the dependency map must also be reviewable.

## 5. Relationship audit: what kind of comparison is this?

The comparison between GUA-W and a Lean proof architecture is classified as follows:

| Proposed comparison | Classification | Reason |
|---|---|---|
| GUA-W Structure and a theorem dependency graph | Comparable relationship | Both describe organized components and relations, but the GUA-W descriptor is not a formal graph theorem. |
| GUA-W Constraint and Lean hypotheses/type requirements | Comparable relationship | Both identify conditions that restrict what can validly follow, but mathematical hypotheses and type-checking rules are not identical. |
| GUA-W Witness and compiler/kernel/checker evidence | Comparable relationship | Both concern how a result is registered or established; each tool has a distinct technical role. |
| A physical system's mechanism and a Lean proof's dependency mechanism | Not established as the same mechanism | The domains and operations differ. Shared descriptive language does not establish common causation. |
| A theorem's proof-relative function and ultimate purpose | Surface resemblance unless separately argued | A role within a derivation does not establish intention or ultimate purpose. |

**Result:** The strongest correspondences are comparable relationships in description and evidence organization. This investigation identifies no basis for claiming that the mathematical proof and a physical or theological process share the same mechanism.

## 6. Boundaries and constraints that materially shape the result

Several boundaries are active in the formal architecture:

1. **Theorem hypotheses:** A theorem application is available only when its required assumptions are supplied.
2. **Dimension threshold:** The theta-lift construction uses a lower bound chosen to satisfy both a geometric dimension condition and an analytic integrability threshold.
3. **Analytic conditions:** Convergence, integrability, compactness, support, and tail estimates are required for the relevant integral arguments.
4. **Character exception:** The universal nonvanishing statement excludes the trivial character at (s=1), where the corresponding L-function has a pole.
5. **Source revision:** A source-level conclusion belongs to the exact revision examined; a changed revision requires renewed inspection.
6. **Verification boundary:** Source inspection, a partial build, a full build, an axiom report, and independent kernel replay are different evidential states.

These boundaries do not merely separate sections of the investigation. They govern which conclusions can be drawn.

## 7. Did GUA-W add investigative value?

A useful test should identify something more than a set of labels.

### Value demonstrated in this case

GUA-W's evidence-oriented questions help keep separate:

- the mathematical target from the route used to establish it;
- a dependency relationship from a shared mechanism;
- a proof term from an executed build;
- a theorem package from its complete transitive provenance;
- source-level understanding from independent verification;
- a tool's output from the full truth of the mathematical claim.

The most concrete benefit is the insistence that the Witness be included in the investigation. The build system, axiom printer, independent checker, source archive, and human reviewer do not provide interchangeable evidence. Naming the Witness forces us to state what each one actually checks.

### What has not been demonstrated

This case does not show that GUA-W discovers a new theorem, shortens the proof, improves the Lean implementation, or supplies a result unavailable to mathematical analysis.

It does not show that all seven descriptors are equally useful. Structure, Constraint, Manifestation, and Witness were particularly discriminating in this application. Purpose required the most caution; Framework required subdivision into several technically different meanings.

That unevenness is a finding, not a defect to hide.

## 8. Counter-tests and possible failure conditions

The framework would fail this test if it:

- renamed Lean's formal objects without clarifying their mathematical role;
- treated every dependency as a causal mechanism;
- equated mathematical hypotheses with software-environment constraints;
- inferred ultimate purpose from a theorem's role in a proof;
- treated source inspection as kernel verification;
- forced every descriptor onto every theorem;
- claimed that a formal proof architecture confirms a theological proposition.

The investigation must also preserve negative results. Where the GUA-W term adds no precision, the ordinary mathematical term should remain primary.

## 9. Current result

**Provisional finding:** GUA-W can function as a disciplined descriptive and evidential audit of a formal mathematical proof architecture. Its value in this case is not to replace mathematics, but to make the relationships among mathematical structure, constraints, proof construction, execution, and witnesses easier to inspect without collapsing them.

This finding is limited to the source-level case examined. It is not evidence of universal superiority, a new mathematical theorem, or completed verification of the Riemann Hypothesis.

### Evidence status

| Claim | Status |
|---|---|
| The source-level RH architecture has been mapped in the companion records | Established at the documented source-inspection level |
| The seven descriptors can be applied without forcing identical mechanisms | Demonstrated provisionally in this case |
| GUA-W helps distinguish architecture from verification | Demonstrated in this case |
| GUA-W independently proves or verifies the RH theorem | Not claimed |
| Full pinned Lean build | Not established in 042-RH-23 |
| Actual transitive axiom report | Not established in 042-RH-23 |
| Independent kernel replay | Not established in 042-RH-23 |
| Universal scientific superiority of GUA-W | Not established |

## 10. Next investigation

The next useful step is not another general description of the seven terms.

It is a controlled dependency audit of one concrete theorem path:

1. Select the final theorem `riemannHypothesis`.
2. Obtain the actual transitive dependency closure from the pinned Lean environment.
3. Compare that closure with the source-level map in 042-RH-24.
4. Mark each dependency as inspected, imported, generated, or unresolved.
5. Record any discrepancy between the map and the actual build graph.
6. Keep the axiom report and independent kernel replay as separate verification outputs.

This would test whether the GUA-W map tracks the actual proof dependency structure or only the investigator's conceptual reconstruction.

**Proposed Investigation 085:** Dependency Closure as a Test of the Witness — Comparing a Source-Level Map with the Actual Lean Dependency Graph.

---

## Source register

- [The New Witness — 042-RH-19: The Actual RH Endpoint](https://github.com/JimmydaSciencePreacher/The-New-Witness/blob/main/INVESTIGATION-042-RIEMANN-HYPOTHESIS-LEAN-EXAMINATION-19.md)
- [The New Witness — 042-RH-20: The Complete Mechanism Inside TLiftK](https://github.com/JimmydaSciencePreacher/The-New-Witness/blob/main/INVESTIGATION-042-RIEMANN-HYPOTHESIS-LEAN-EXAMINATION-20.md)
- [The New Witness — 042-RH-21: The Remaining RH Bridge](https://github.com/JimmydaSciencePreacher/The-New-Witness/blob/main/INVESTIGATION-042-RIEMANN-HYPOTHESIS-LEAN-EXAMINATION-21.md)
- [The New Witness — 042-RH-22: The Outer Dependency Ledger](https://github.com/JimmydaSciencePreacher/The-New-Witness/blob/main/INVESTIGATION-042-RIEMANN-HYPOTHESIS-LEAN-EXAMINATION-22.md)
- [The New Witness — 042-RH-23: The Verification Gate](https://github.com/JimmydaSciencePreacher/The-New-Witness/blob/main/INVESTIGATION-042-RIEMANN-HYPOTHESIS-LEAN-EXAMINATION-23.md)
- [GUA-W Creation Language](https://github.com/JimmydaSciencePreacher/GUA-W-Language-of-Creation/blob/main/CREATION_LANGUAGE.md)
- [GUA-W Four-Question Study Method](https://github.com/JimmydaSciencePreacher/GUA-W-Language-of-Creation/blob/main/FOUR-QUESTION-STUDY-METHOD.md)
- [GUA-W Foundational Research Method](https://github.com/JimmydaSciencePreacher/GUA-W-Language-of-Creation/blob/main/FOUNDATIONAL_RESEARCH_METHOD.md)

**Governing rule:** Let the mathematical and verification evidence determine what GUA-W can legitimately describe. Do not let the vocabulary predetermine the result.
