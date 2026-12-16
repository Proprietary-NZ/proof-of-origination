---
title: "Proof of Origination"
subtitle: "An open architecture for authenticated digital relationships and governed authority"
author: "Michael Simpson | Proprietary"
date: "16 December 2026 | Discussion draft v0.1"
geometry: margin=25mm
fontsize: 11pt
documentclass: article
papersize: a4
colorlinks: true
---

**ORCID:** [0009-0008-0616-1637](https://orcid.org/0009-0008-0616-1637)  
**DOI:** [10.5281/zenodo.25226201](https://doi.org/10.5281/zenodo.25226201)  
© 2026 Michael Simpson — Proprietary. Manuscript licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).  
**Research correspondence:** [research@proprietary.co.nz](mailto:research@proprietary.co.nz)  
**Status:** Proposed architecture and bounded research experiments. Feedback invited. Not peer reviewed, a production security protocol, or a certification.

# Abstract

A convincing digital communication need not come from an authorised party, and an authentic communication need not authorise its requested effect. We propose an architecture in which both parties independently establish an eligible relationship, agree the meaning and format of communications, and maintain evidence of eligibility. Origination, receipt, conformity, permission, execution and settlement are separate outcomes. Failure to establish a necessary outcome prevents its dependent consequence. Existing cryptographic mechanisms provide the intended foundation; no new cipher or cryptographic security result is claimed. Initial experiments exercise a small assembler admission predicate and a signed, encrypted envelope using fixed test credentials. Adversarial testing identifies missing evidence checks and limits of the implementation. A self-contained native-code experiment accompanies the discussion draft. We invite independent testing, implementation and standardisation, and propose to publish further evidence from controlled operational trials.

**Keywords:** proof of origin; bilateral authentication; authorisation; communication contracts; provenance; security architecture; replay; outcome verification

# 1. The problem

Digital systems frequently need to determine whether incoming information may influence a protected process. A plausible message is not evidence of legitimate origin. An authentic message is not evidence of the truth of its contents or the authority to carry out an action. Improving the ability to distinguish deceptive content can help, but cannot replace an independently specified authority boundary.

Our question is whether a mutually established, continuously governed relationship can make the permitted consequences of communication more explicit and more readily verifiable. The architectural proposition is simple: **information received from outside is information, not an instruction to execute.** A receiving organisation can independently determine that an action is permissible; the message does not grant that permission to itself.

The intended contribution is a composition of known techniques and business obligations. It is not a new cryptographic primitive or a claim that established systems do not already provide similar functions.

# 2. Mutuality, reciprocity and responsibility

Mutuality requires independent assent by both parties to the relationship. Reciprocity requires each party to discharge its own applicable obligations. Equitable responsibilities need not be identical: a bank and a customer do not have the same infrastructure, powers or ability to manage risk. We propose that greater control, knowledge and capability should carry greater responsibility. This is a design and governance principle, not an assertion about existing legal liability.

"Known-only" means that the relevant protected communication class is available only to enrolled, eligible parties. It need not prevent an organisation receiving general enquiries via a separately governed channel. Enrolment itself is a protected process, requiring independent identity evidence and approval; it must not be accomplished merely by presenting an incoming request as trustworthy. Either party can withdraw its own permission. No central service operated by the author is necessary.

For this paper, proof of origination means verifiable evidence linking intact content, its context and its declared sender to an enrolled cryptographic identity, under specified key-custody and trust assumptions. It does not establish the identity of a particular human who composed a message, its factual truth, lack of endpoint compromise, or legal non-repudiation. A bilateral handshake is intended to provide evidence of current relationship eligibility; it cannot substitute for provenance of material produced earlier.

# 3. Outcome contract

The architecture separates the following obligations. Each must be independently established when applicable; unavailability is not assent.

| Outcome | Evidence required (design proposition) |
|---|---|
| Relationship | Independently authorised enrolment, identities, roles and scope |
| Agreement | Both parties assent to the same versioned communication contract |
| Origination | Authenticated integrity and sender binding to message and context |
| Continuity | Valid current required responses and applicable session state |
| Conformity | Exact type, format, required data and permitted references |
| Permission | Independent current policy decision for the intended consequence |
| Receipt and release | Explicit, separately recorded outcomes; no premature disclosure |
| Settlement | Authoritative business disposition and evidence of any committed effect |

The contract has a direction, version, defined purposes, accepted types and their required, optional, conditional and prohibited fields. It names the permitted responses, dependencies, scope, authority, deadlines and recovery policy. The handshake must establish agreement on the precise contract representation and current relationship. Each message must be bound to its own context, including relationship, direction, agreed type/version, identity and sequence/epoch. A receiving party must check that contract independently and use correlated acknowledgements that report only what was actually established.

For example, a synthetic **PAYMENT** communication requires a transaction reference, payer, recipient, amount and currency. Missing obligatory currency is a rejection, not an invitation to infer it. A synthetic **ENQUIRY** has a different purpose and fields; a request to execute payment embedded in an enquiry has no payment authority. An authentic payment with complete fields still requires independent business approval. These are illustrative rules, not a SWIFT or ISO 20022 implementation. Real financial contracts should reuse appropriate industry-defined message standards.

Questions material to an outcome must remain visible until resolved. Knowledge that a message has been received does not mean that missing evidence has been obtained. A separately permitted clarification or status enquiry can resolve a hold; neither an unasked question nor an inferred answer can justify release.

# 4. Communication boundary and continuity

An implementation might place independent verification points on either side of a firewall. The outside point can check its own communication boundary; the inside point can enforce its own release policy and retrieve authorised information from staging. This is a possible topology, not a validated installation recipe. An intermediary is authorised only for its particular role, not automatically entitled to plaintext or business execution. Additional participating hops create additional dependencies.

For live communication, the parties agree what constitutes a required reply and its deadline. When such a reply is outstanding, the dependent step cannot advance. The first missed required deadline causes local termination of the affected attempt; an explicit authenticated disconnect can cause immediate termination. No late reply restores an abandoned attempt. An authenticated refusal is different from loss of contact. Neither party needs the other's permission to stop. Timing provides evidence of liveness or unusual conditions, not identity or proof of absence of a relay. We have not determined suitable timing thresholds or the cost of repeated restarts.

For a collective process, the parties may agree that individual messages form a string. Each message has its own evidence obligations, but intermediate acknowledgements do not establish completion. A final END must bind the relevant membership and content; the receiver compares against its own records before collective commitment. In an illustrative payment batch, the sender declares count and value by currency at END; the receiver independently computes those figures and compares exact content and associations. Equal totals alone do not establish that the intended recipients received the intended amounts.

Fallback is agreed beforehand: hold retainable work, or invalidate the agreed provisional work and preserve history. An irreversible effect cannot be undone by restarting. If a receiver commits but its final acknowledgement is lost, the sending party must reconcile authoritative recorded status before requesting another effect. Reconnection is not permission to repeat a transaction. Exactly-once execution, durable settlement and restart safety have not been demonstrated.

An asynchronous message does not require the sender to be online during retrieval. Its origin must be independently verifiable, and its confidential content protected for the intended recipient. The retrieval session establishes current eligibility for release, not the past origin or truth of the message. Retention, archive access and key retirement are distinct requirements.

A remaining open design decision is whether an authenticated, durably received transport record consumes its position even when its business content is refused or held. Separating transport receipt from business settlement is a promising candidate. It must preserve message identity, nonce uniqueness, dependency semantics, recovery and the independently authorised effect; no sequence policy is assumed proved.

## 4.1 Independently governed internal relationships

Consider four verification endpoints: A internal, A boundary, B boundary and B internal. The A-boundary to B-boundary relationship uses a common, mutually agreed external contract. Each organisation independently governs its own internal-to-boundary relationship, including both directions, and need not adopt the other organisation's internal representation. The receiving endpoint determines admission under its own policy and the agreed contract. Each link has scoped credentials and state; authority on one link does not automatically transfer to another.

Where the reader and writer are controlled as a pair, the pair can agree its own machine-readable symbols and attributes. Illustratively, a, b and c could denote positive, negative and neutral states; the representations and their widths are choices of that pair. Neutral must be explicitly distinguished from silence, missing evidence and approval. A representation may remain fixed or change at an acknowledged step under an agreed context, version, direction and sequence. Mandatory meaning, integrity, freshness and permission requirements do not change with representation. Both endpoints must establish agreement before dependent release; ambiguity and failed continuity invoke the agreed refusal or termination rule. This is supplementary representation design, not a new cipher or a claim that a larger alphabet improves cryptographic security.

An organisation may stop and re-establish its own internal relationship without necessarily abandoning the external one, provided the independent external eligibility conditions still hold. No interrupted dependent process may advance or repeat a committed effect merely because a new link exists. A known-only external channel can restrict participation to enrolled eligible counterparts; local isolation does not eliminate denial of service. Test both a fixed and a changing representation, including isolation, restart, resource cost and the preservation of all required outcomes. These are proposed experiments, not demonstrated protection.

# 5. Cryptographic foundation

The intended design uses established authenticated key establishment and encryption, authenticated context and suitably scoped credentials. In an isolated experimental envelope we used Ed25519 signatures [1] and ChaCha20-Poly1305 authenticated encryption [2] through a library; we did not implement cryptographic primitives in assembler. Nonce uniqueness, key lifecycle, authenticated negotiation, revocation and recovery require explicit protocol design and review. Selection of a production protocol and post-compromise recovery remain open. We make no claim of resistance to AI or quantum computation.

Signed alphabetic arithmetic was considered as an illustrative encoding. For alphabet index i from 0 to 25 and shunt k, the shifted index is (i + k) mod 26; writing the indices as signed values centred near zero changes neither the number of possibilities nor the underlying arithmetic. This is not offered as a security mechanism. It is unnecessary to the architecture.

## 5.1 Existing mechanisms

The separation of authentication and authorisation is consistent with NIST's zero-trust architecture [3]. ISO/IEC 13888-1 provides a model for non-repudiation evidence [4]; AS2 defines secure business interchange with receipt mechanisms [5]. ISO 20022 maintains structured financial message definitions and business-process resources [6]. These are relevant building blocks and comparisons, not assertions of equivalence or compliance. We invite readers to identify existing implementations that already satisfy the proposed joined outcome. The contribution to investigate is whether explicit separation and composition of the obligations, with bilateral governance and reproducible evidence, produces operational value.

# 6. Experimental evidence and limitations

Experiments were run on Linux x86-64 with GNU assembler/GCC. The native experiment is a pure admission predicate: four externally supplied flags must equal one, the expected and received full-width unsigned sequence must match, and the sequence must not be exhausted. Return zero means only that this predicate passed. It does not establish that its inputs were obtained from real verifiers.

| Internal experiment (v0.3) | Reported observation |
|---|---|
| Pure-function suite (including separate arithmetic illustration) | 5,458 / 5,458 |
| Signed/encrypted envelope, fixed credentials | 184 / 184 |
| Independent native decision grid | 692,224 / 692,224 |
| Independent envelope reference checks | 34 / 34 |
| Individual bit alterations of one fixture frame | 1,368 refused |

The independent AI-assisted adversarial review used two Python/library runtime combinations on one host. A local rerun reused its independent checks and reproduced substantive v0.3 findings; this is a reproducibility exercise, not a second independent oracle. A separate supplement for this discussion draft rebuilds the unchanged native predicate and tests a new finite grid of 589,824 valid ABI-domain input combinations in both normal and optimised Python. Both runs passed. The expected function is a new restatement of the same specified predicate, not an independently approved oracle. Build, source and checker hashes and the Python optimisation level accompany the output.

The experimental envelope is **not** supplied as deployable code with this draft. The adverse review confirmed that omitted local policy decisions can be treated as success, malformed gate results can cause incorrect admission, and out-of-range caller integers can be narrowed before reaching the native decision. The unchanged assembler compares sequences at full width; a deliberately narrowed comparison exposed a missing discriminator in an earlier suite, not an actual defect in that assembler. Reinitialisation with unchanged credentials permits replay in the model; overlapping receive calls can admit twice; success-only sequence increment can impede following communications after refusal. These are experimental or integration findings, not demonstrations of remote exploitation or real financial loss.

The companion discussion paper, *Outcome-Based Verification* ([10.5281/zenodo.25226273](https://doi.org/10.5281/zenodo.25226273)), describes why an intact final outcome can conceal a missing constituent obligation. Correcting these boundary defects and running independently specified typed tests is the next build milestone. A genuine bilateral handshake has not been implemented or verified.

# 7. Threat boundary and deployment research

The proposed controls concern eligible participation, message integrity, replay decisions, typed admission and independent permission to effect change. The design is not a substitute for other security controls. Its objective is not to assume an authenticated endpoint is trustworthy, but to contain the consequences of compromise through independently governed relationships and separately established execution authority. Compromised authorised endpoints, fraudulent enrolment, stolen credentials, malicious insiders, misuse of genuine permissions, availability attacks and implementation defects all remain material threats. An isolated appliance must enforce policy as well as protect credentials; simply moving keys outside the application does not establish authorised use.

A small organisation might use dedicated communication verification appliances outside or inside its firewall, or both. A larger organisation may integrate the same obligations into its architecture, with separately scoped internal services and multiple verification points. Neither topology is a guarantee of internal security. Assembler is offered as a legible processor-specific example; others may implement the contract in high-level languages, firmware or hardware, independently checked against specified outcomes. No ASIC implementation is demonstrated.

Our proposed next experiment is controlled use within our own infrastructure: isolated endpoints, test communications and no access to sensitive production systems initially. Measure authentication and rejection behaviour, loss and restart costs, hold duration, recoverability, duplicate prevention, and practical integration. Expand use only within separately verified scope. Publish negative results as well as successes.

# 8. Invitation and public offering

This discussion draft is intended to encourage others to test, improve or implement the design and to consider whether independent standards could specify relevant obligations. No purchase, subscription or continuing relationship with Proprietary is intended. We invite voluntary contributions from organisations that derive value, to support further freely available research. The research is not offered as a warranted product, a certification or a continuing support service. No regulatory or commercial adoption is claimed.

We would welcome evidence of a counterexample, an existing equivalent design, a material missing obligation, a reproducibility failure or an implementation alternative. Please identify the version, scope, affected outcome and evidence. Send feedback and responsible vulnerability reports privately to [research@proprietary.co.nz](mailto:research@proprietary.co.nz). Revised papers will incorporate relevant feedback and the results of controlled internal work, including limitations and failed propositions.

## Reference implementation and invitation to test

The accompanying `Admission_Predicate_Discussion_Supplement_v0_1.zip` contains an experimental x86-64 assembler admission predicate, its runnable checker and scoped evidence. The source is available under the [MIT Licence](https://opensource.org/license/mit) for independent examination, testing, adaptation and development. It is not the complete proposed architecture or a deployable security protocol.

Our own implementation and verification programme continues in parallel; additional code, results, failures and operational findings will be incorporated in subsequent revisions as evidence becomes available. Readers are invited to test and challenge both the specification and the implementation. Research correspondence and responsible vulnerability reports may be sent to [research@proprietary.co.nz](mailto:research@proprietary.co.nz). The research software is provided as is under its licence, without warranty or certification. Contributions are voluntary; no payment or continuing relationship is required.

# References

1. Josefsson, S., and Liusvaara, I. (2017). *Edwards-Curve Digital Signature Algorithm (EdDSA).* RFC 8032. <https://www.rfc-editor.org/info/rfc8032/>
2. Nir, Y., and Langley, A. (2018). *ChaCha20 and Poly1305 for IETF Protocols.* RFC 8439. <https://www.rfc-editor.org/rfc/rfc8439.html>
3. Rose, S., Borchert, O., Mitchell, S., and Connelly, S. (2020). *Zero Trust Architecture.* NIST SP 800-207. <https://doi.org/10.6028/NIST.SP.800-207>
4. ISO/IEC (2020). *13888-1:2020, Information security - Non-repudiation - Part 1: General.* Public catalogue abstract. <https://www.iso.org/standard/76153.html>
5. Moberg, D., and Drummond, R. (2005). *MIME-Based Secure Peer-to-Peer Business Data Interchange Using HTTP, Applicability Statement 2 (AS2).* RFC 4130. <https://www.rfc-editor.org/info/rfc4130/>
6. ISO 20022. *Repository: Data Dictionary and Business Process Catalogue.* <https://www.iso20022.org/standardsrepository>

References are an initial positioning review, not a systematic survey. Companion research code: `Admission_Predicate_Discussion_Supplement_v0_1.zip` (native predicate and finite checker; no network receiver).
