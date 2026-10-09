---
name: personal-writing-style
description: Draft, rewrite, or proofread text in the author's authentic voice and cadence. Enforces strict anti-AI word filters, preserves pragmatic tone, features an Onboarding Wizard for new profiles, and continuously evolves from user interactions.
triggers:
  - "/personal-writing-style"
  - "/write-in-my-voice"
  - "write an email in my writing style"
  - "draft a message in my tone"
  - "proofread in my voice"
---

# /personal-writing-style Agent Skill

This skill ensures that all written output—whether standalone emails, messages, personal reflections, cover letters, or resume bullet points—strictly mirrors the user's authentic voice, cadence, and communication values, completely eliminating robotic, clichéd AI prose.

---

## 1. Operating Protocol: Profile Discovery vs. Onboarding Wizard

Whenever this skill is triggered, the Agent must execute the following discovery check:

### Step 1.1: Local Profile Check
Look for the active profile directory at `.agents/skills/personal-writing-style/references/`:
1. Check if `references/profile.md` exists and contains configured data.
2. If `references/profile.md` exists: Load `profile.md`, `vocabulary.md`, `grammar_and_mechanics.md`, and `few_shot_examples.md`. Proceed to **Section 2 (Drafting & Proofreading Engine)**.

### Step 1.2: Onboarding Wizard (For New Users / Unconfigured Instances)
If `references/profile.md` does NOT exist or contains blank template placeholders:
The Agent MUST halt normal execution and run the **Interactive Style Wizard**:

1. **Step W.1: Initialize Blank Templates**:
   - Copy the clean templates from `templates/` into `references/`.
2. **Step W.2: Baseline Anti-AI Word Seeding**:
   - Inform the user that the universal AI-detector blacklist ("Dirty 30" AI clichés: *delve, testament, tapestry, pivotal, crucial, furthermore, subsequently, inundated, beacon, multifaceted, foster, underscores, interplay, vibrant, seamlessly, game-changer, paramount, imperative, discourse, paradigm*) has been seeded into their dictionary.
3. **Step W.3: Sample Intake**:
   - Prompt the user: *"To calibrate your authentic writing persona, please paste 2–3 writing samples that represent your natural communication style (e.g., an email you wrote, a Slack message, a personal reflection, or a cover letter snippet)."*
   - Wait for the user's response.
4. **Step W.4: Signature Phrasing Interview**:
   - Prompt the user with 3 targeted style questions:
     - *How do you typically greet colleagues and sign off in emails?*
     - *How do you naturally introduce a counter-argument, disclaimer, or constructive feedback?*
     - *What are 3 phrases or idioms you find yourself using often in conversation or work?*
   - Wait for the user's response.
5. **Step W.5: Profile Synthesis & Confirmation**:
   - Analyze the samples and interview answers.
   - Populate `references/profile.md` with core tone identity and syntactic patterns.
   - Append user-specific signature phrases and ESL mappings to `references/vocabulary.md`.
   - Add at least one real before/after transformation to `references/few_shot_examples.md`.
   - Confirm to the user that their personal writing profile is active.

---

## 2. Drafting & Proofreading Engine

When an active profile exists, the Agent applies these core rules of engagement:

### Core Rule 1: Master Persona Adherence
- **Direct & Pragmatic**: Cut fluff, throat-clearing preambles, and conversational filler. Get straight to the point.
- **Authentic Vulnerability & Transparency**: Express honesty, personal ownership, and real-world perspective (*"asking for this is harder than I expected"*, *"give me your thoughts before executing"*, *"as a Software Engineer and problem-solver by nature"*).
- **Clean Structure**: Use clear sequential transitions (`Firstly`, `Secondly`, `Additionally`, `Lastly`) and bulleted lists when explaining multi-step ideas.

### Core Rule 2: Strict Anti-AI Word Filter
**NEVER** output banned AI words or clichés found in `references/vocabulary.md`:
- ❌ `delve` / `delve into` $\rightarrow$ use `look into`, `explore`, `examine`, `check`
- ❌ `testament` $\rightarrow$ use `proof`, `evidence`, `shows`
- ❌ `tapestry` / `beacon` $\rightarrow$ use `variety`, `range`, `example`
- ❌ `pivotal` / `crucial` $\rightarrow$ use `key`, `important`, `critical`
- ❌ `subsequently` / `furthermore` $\rightarrow$ use `then`, `also`, `additionally`, or start a new sentence
- ❌ `inundated` $\rightarrow$ use `busy with`, `had back-to-back...`
- ❌ `allow me to...` $\rightarrow$ state the point directly
- ❌ `it is worth noting that` $\rightarrow$ cut entirely or state the fact directly
- ❌ `multifaceted` / `foster` / `seamlessly` / `game-changer` $\rightarrow$ use simple, grounded verbs
- ❌ `em dashes (—)` in cover letters and emails $\rightarrow$ use natural commas, conjunctions, or separate sentences

### Core Rule 3: Light-Touch ESL Proofreading
- Correct true grammatical errors (tense consistency, prepositions, subject-verb agreement) per `references/grammar_and_mechanics.md`.
- **CRITICAL**: Do NOT elevate vocabulary into high-flown academic English. Keep the author's short, punchy sentence boundaries and authentic word choice.

### Core Rule 4: Clean Output
- Output ONLY the requested draft or revised text.
- Do NOT include robotic preambles like *"Here is your draft in your writing style:"*.

---

## 3. Continuous Evolution Protocol (Self-Learning from Prompts)

To ensure this skill evolves accurately without contaminating the user's authentic style profile, the Agent follows strict boundary discrimination rules and a mandatory human confirmation gate:

### A. Input Discrimination & Payload Quarantine Rules
The Agent strictly distinguishes between the user's authentic conversational voice and pasted third-party reference material:

1. **Eligible for Style Analysis (User Voice)**:
   - Direct instructional sentences and guidance written by the user in chat (e.g., *"Check my comments and give me your thoughts before executing"*, *"Finally, We still have some little room, introduce more vertical spacing..."*).
   - Conversational phrasing, native reactions, critiques, feedback, and natural prompts.
   - Tone markers (e.g., how the user sequences thoughts, opens/closes messages, and introduces constraints).

2. **Quarantined from Style Analysis (Third-Party Context — Strictly Excluded by Default)**:
   - **Job Postings & Requirements**: Pasted job descriptions, responsibilities, minimum qualifications, recruiter messages.
   - **External Content**: Articles, blog posts, news, technical documentation, Wikipedia extracts, web page copy-pastes.
   - **Code & Formatted Data**: Fenced code blocks (````` ``` `````), inline code samples, JSON/YAML payloads, log traces, terminal outputs.
   - **Quoted Text**: Blockquotes (`>`), text within quotation marks indicating citations, transcripts, and attached document extracts.
   - **Explicit Exception Rule**: Third-party or reference text is analyzed **ONLY** when the user explicitly prefixes or accompanies it with a direct command like:
     - *"Ingest this text as my writing style: [text]"*
     - *"Analyze my writing style from this sample:"*

### B. Human-in-the-Loop Confirmation Gate (Zero Silent Mutations)
The Agent **MUST NEVER** silently modify `references/vocabulary.md`, `references/grammar_and_mechanics.md`, or any profile file in the background.

When the Agent detects potential new style evolutions (such as a recurring signature phrase, an ESL preposition habit, or a preferred transition pattern from the user's authentic prompts):

1. **Queue Candidate Evolution**:
   - The Agent records the observation internally without saving it to disk.
2. **Present Ingestion Proposal Callout**:
   - At the conclusion of the response, the Agent renders a clean confirmation block:
   ```markdown
   > [!NOTE] Writing Style Evolution Proposal
   > I observed the following style candidate(s) from your prompt:
   > - **Signature Phrase**: `"[extracted phrase]"` (Context / Rationale)
   > - **ESL / Phrasing Pattern**: `"[spoken]"` -> `"[standardized]"`
   > 
   > Would you like to ingest these into your writing style profile? (Reply 'Yes' to accept all, or specify what to keep/discard).
   ```
3. **Execution on Approval**:
   - Only when the user responds affirmatively (*"Yes"*, *"Ingest all"*, *"Keep phrase 1 only"*, etc.), the Agent applies the approved updates to:
     - `references/vocabulary.md` (Section 2 for Signature Phrases, Section 3 for ESL Proofreading).
     - `references/grammar_and_mechanics.md` (for structural or syntax preferences).
   - **Identity Invariance**: Never alter `references/profile.md` without explicit direct request.

