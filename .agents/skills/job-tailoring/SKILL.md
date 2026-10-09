---
name: job-tailoring
description: Help tailor a resume and application assets for a specific job posting or description.
action_verbs:
  led_project:
    - Administered
    - Arranged
    - Chaired
    - Coordinated
    - Directed
    - Executed
    - Delegated
    - Headed
    - Managed
    - Operated
    - Orchestrated
    - Organized
    - Oversaw
    - Planned
    - Produced
    - Programmed
    - Spearheaded
  envisioned_brought_to_life:
    - Built
    - Charted
    - Created
    - Designed
    - Developed
    - Devised
    - Founded
    - Engineered
    - Established
    - Formalized
    - Formed
    - Formulated
    - Implemented
    - Incorporated
    - Initiated
    - Instituted
    - Introduced
    - Launched
    - Pioneered
    - Proposed
  increased_efficiency:
    - Accelerated
    - Achieved
    - Advanced
    - Amplified
    - Boosted
    - Capitalized
    - Conserved
    - Consolidated
    - Decreased
    - Deducted
    - Delivered
    - Enhanced
    - Expanded
    - Expedited
    - Furthered
    - Gained
    - Generated
    - Improved
    - Increased
    - Lifted
    - Maximized
    - Outpaced
    - Reconciled
    - Reduced
    - Saved
    - Stimulated
    - Sustained
    - Yielded
  changed_improved:
    - Centralized
    - Clarified
    - Converted
    - Customized
    - Digitized
    - Integrated
    - Merged
    - Modernized
    - Modified
    - Overhauled
    - Redesigned
    - Refined
    - Refocused
    - Rehabilitated
    - Remodeled
    - Reorganized
    - Replaced
    - Restructured
    - Revamped
    - Revitalized
    - Simplified
    - Standardized
    - Streamlined
    - Strengthened
    - Transformed
    - Updated
    - Upgraded
  managed_team:
    - Aligned
    - Cultivated
    - Directed
    - Enabled
    - Facilitated
    - Fostered
    - Guided
    - Hired
    - Mentored
    - Mobilized
    - Motivated
    - Recruited
    - Shaped
    - Supervised
    - Taught
    - Trained
    - Unified
    - United
  brought_in_partners:
    - Acquired
    - Closed
    - Forged
    - Navigated
    - Negotiated
    - Partnered
    - Pitched
    - Secured
    - Signed
    - Sourced
    - Upsold
  supported_customers:
    - Advised
    - Advocated
    - Coached
    - Consulted
    - Educated
    - Fielded
    - Informed
    - Recommended
    - Resolved
  research_analysis:
    - Analyzed
    - Assembled
    - Assessed
    - Audited
    - Calculated
    - Compiled
    - Discovered
    - Evaluated
    - Examined
    - Explored
    - Forecasted
    - Identified
    - Interpreted
    - Interviewed
    - Investigated
    - Mapped
    - Measured
    - Modeled
    - Projected
    - Qualified
    - Quantified
    - Reported
    - Surveyed
    - Tested
    - Tracked
    - Visualized
  communicated:
    - Authored
    - Briefed
    - Campaigned
    - Coauthored
    - Composed
    - Conveyed
    - Convinced
    - Corresponded
    - Counseled
    - Critiqued
    - Defined
    - Documented
    - Drafted
    - Edited
    - Illustrated
    - Lobbied
    - Outlined
    - Persuaded
    - Presented
    - Promoted
    - Publicized
    - Reviewed
    - Wrote
  oversaw_regulated:
    - Adjudicated
    - Authorized
    - Blocked
    - Dispatched
    - Enforced
    - Ensured
    - Inspected
    - Itemized
    - Monitored
    - Screened
    - Scrutinized
    - Verified
  achieved:
    - Attained
    - Completed
    - Demonstrated
    - Finished
    - Earned
    - Exceeded
    - Outperformed
    - Overcame
    - Reached
    - Showcased
    - Succeeded
    - Surpassed
    - Targeted
    - Won
---

# /job-tailoring Agent Skill

**Trigger**: `/job-tailoring` or requests like "I have this Job posting with the following job description or job posting link, I want you to help me to tailor my resume for this offer"

## Overview
This skill assists the user in tailoring their resume and application for a specific job offer. It requires the user's current information (from context, OKF markdown files, or an attached resume) and the job description.

## Steps

Follow these steps strictly. This skill uses a **Human-in-the-Loop** approach. At specific steps, you MUST stop and ask the user for input or approval, waiting for their response before proceeding.

### Step 1: Profile Context Discovery & Job Description Analysis
- **Profile Context Discovery (Hierarchical Protocol)**:
  - The Agent MUST locate the candidate's professional profile/experience using the following prioritized search order:
    1. **Workspace Catalog Check**: Scan the workspace and environment for any structured user profile or career metadata files (e.g., under `knowledge-catalog/**/*.md`, `.agents/skills/personal-knowledge/*.md`, or any `.md` file containing `profile` or `resume` in its filename). If found, read these files as the primary source of truth for the candidate's experience.
    2. **Conversation Context Check**: Check the current conversation context for any uploaded or attached resume document or text.
    3. **Human-in-the-Loop Fallback**: If no profile or resume is found through the workspace scan or conversation context, the Agent MUST pause and ask the user: *"I could not locate a pre-existing profile in your workspace or chat context. Please upload your resume or paste your professional background here to begin."* Wait for the user's response before proceeding.
- **Job Description Analysis**:
  - Extract, analyze, and read the JOB description from all the listed sources provided by the user (links or text).

### Step 2: Initialize Workspace
- Extract the `[Company]` and `[Role]` from the job description.
- Create a new directory at the active workspace root: `./JOB Applications/[Company] - [Role]/`.
- Create a file inside this folder named `1 - Job Description Details.md`.
- Save the complete, unedited raw job description along with the URL (if it exists) into this file.

### Step 3: Grouping Method Breakdown
- Analyze the job description and use the "Grouping Method Overview" to break down the job requirements and suitability.
- **Grouping Method Overview**: Group related job requirements and objectives together into categories. This provides a better understanding of the position. Examples:
  - *Financial Skills*: [List of financial skills listed in the JD]
  - *General Office/Management*: [List of General Office or Management Skills listed in the JD]
  - *Technical*: [List of Technical Skills required and listed in the JD]
- Save these results in a file named `2 - Job description breakdown.md` using standard Markdown frontmatter and place it in the folder created for this job application (`./JOB Applications/[Company] - [Role]/`).

### Step 4: Job Matching Summary
- Analyze the results from the Grouping Method and match them with the user's personal profile.
- Score the match on a scale of 1 to 100.
- Create a summary of the skills, responsibilities, duties, and achievements from the profile that highlight and cover the requirements in the JD.
- **CRITICAL**: When listing matching statements, achievements, and responsibilities for each job in the Professional Experience section, you **MUST** use the exact same text/wording as it is written in the source profile. Do NOT rephrase, edit, or summarize the text.
- Save this analysis in a file named `3 - Job Matching Summary.md` using standard Markdown frontmatter and place it in the folder created for this job application.
- **Example Summary Format**:
  - **Skills**: [bullet list of current skills in the profile that match the JD]
  - **Professional Experience**:
    ### [Company] - [Role]
    - [Exact matching statement from source profile 1]
    - [Exact matching statement from source profile 2]

    ### [Company 2] - [Role]
    - [Exact matching statement from source profile 1]


### Step 5: Tailoring Experience (Human-in-the-Loop)
- Take the exact matching statements from Step 4 (grouped by company) and rephrase/tailor them according to the job description using either the **P-A-R** or **XYZ** statement method (described below). Each statement must be **no more than 220 characters** (in case they are already tailored).
- **INTERACTIVE SELECTION**:
  - The Agent MUST prompt the user to choose which statement method (**P-A-R** or **XYZ**) they would like to use.
  - The Agent MUST analyze the target Job Description and recommend the formula that fits best. For example:
    - Recommend **XYZ** for technical, engineering, financial, data, or metrics-heavy roles.
    - Recommend **P-A-R** for leadership, project management, operations, or customer-facing roles.
- **QUANTIFICATION METRICS**:
  - Whichever method is selected, the Agent must use numbers to showcase the value provided. Use these 4 metrics to quantify experiences:
    1. **Growth (KPIs)**: What did you add to the company? How did you help the company grow? (*e.g., revenue, new technologies/processes adopted*)
    2. **Reduction (Efficiencies)**: How did you help the company save or reduce in order to operate more efficiently? (*e.g., time, budget, employee/client turnover*)
    3. **Impact (Value)**: How many people did you help internally or externally? (*e.g., number of teams led, users/customers impacted, clients managed*)
    4. **Frequency (Volume)**: How frequently did you do a particular task? (*e.g., key high-volume responsibilities in the job description*)
- **ACTION VERBS ENRICHMENT**:
  - Select strong action verbs from the `action_verbs` dictionary in the YAML frontmatter of this skill.
  - **CRITICAL**: To keep the resume dynamic and impactful, do NOT repeat the same action verb within the tailored experience bullet points.
- **AUTHENTIC VOICE & ANTI-AI CHAINING**:
  - Cross-reference `.agents/skills/personal-writing-style/references/vocabulary.md`.
  - Ensure all tailored statements strictly eliminate banned AI buzzwords (`delve`, `testament`, `pivotal`, `crucial`, `furthermore`, `seamlessly`, etc.) and adhere to the candidate's authentic problem-solver voice.
- **GROUND TRUTH EXPERIENCE INTEGRITY**:
  - Strictly derive all professional experience from `knowledge-catalog/Personal Knowledge/`.
  - **NEVER** fabricate, infer, or invent fictional freelance, consulting, or self-employed roles.
  - If tailoring for an entry-level, career-pivot, or retail role, adapt the candidate's genuine employers and history by paraphrasing transferable soft skills (customer service, teamwork, computerized inventory, fast-paced attention to detail), rather than inventing unlisted positions.
- **HUMAN-IN-THE-LOOP**: If the profile's experience lacks a specific and important skill or statement, pause and ask the user open questions to identify the achievement and statement. **Wait for the user's response.** Once the user responds, incorporate the feedback.
- If additional details/statements were added during the Human-in-the-loop iteration, add those statements to the corresponding company and role sections to which they belong.
- **Formatting & Ordering**: Group everything by `### [Company] - [Role]`. Within each section, place the bullets in the order they were collected: first the rephrased statements from Step 4, followed by the new statements from the Step 5 Human-in-the-loop iteration.
- Once the tailoring is completed, the user has answered the questions and the matching level increased to at least **85%**, save the analysis in a file named `4 - Job Matching Tailoring Experience.md` using standard Markdown frontmatter and place it in the folder created for this job application.

#### P-A-R Statement Method
PAR stands for Problem, Action, Result. It demonstrates the ability to showcase professional achievements, demonstrating your ability to identify issues, take initiative, and deliver tangible results.
- **Problem**: Describe the problem concisely (e.g., "Faced declining customer satisfaction scores due to long response times.").
- **Action**: Use strong action verbs and detail the steps taken (e.g., "Implemented a new ticketing system and developed a knowledge base.").
- **Result**: Quantify achievements using numbers, percentages, or time frames (e.g., "Reduced average response time by 40% and improved customer satisfaction scores from 3.2 to 4.7 within three months.").
- Examples of ordering:
  - *[Problem] [Action] [Result]*
  - *[Action] [Result] [Problem]*
  - *[Result] [Action] [Problem]*

#### XYZ Statement Method
XYZ stands for Accomplished [X], as measured by [Y], by doing [Z]. It is a highly structured, performance-focused framework that ensures every bullet point starts with a clear accomplishment, quantifies its impact, and details the method used.
- **Accomplished [X]**: Start with a strong action verb and state what was achieved (e.g., "Increased customer satisfaction", "Implemented a new HRIS platform").
- **As measured by [Y]**: Provide a specific, quantifiable metric that proves the achievement (e.g., "by 18%", "improving HR efficiency by 25%").
- **By doing [Z]**: Describe the action, technology, or method used to get the result (e.g., "by implementing survey feedback", "using organizational knowledge and targeted tech research").

### Step 6: Corporate Intelligence Brief & Professional Statement
- Write a Corporate Intelligence Brief: A concise, 300-word summary detailing what the target company does, its core challenges, and how the user's profile naturally solved their problems.
- Craft a Professional Statement: Around 300 characters or less, using the profile experience and keywords from the JD. Create a powerful value proposition that could attract a Recruiter's attention in under 5 seconds of skimming.
- Write "Career Highlights": A summary of the top 3 highlights that resonate with the Job Description and align with the profile's experience. Make sure these highlights are written using the P-A-R method, are drawn from the professional experience as a summary of the best highlights, and do not repeat the professional experience tailoring. Each highlight must be less than 220 characters.
- Save this in a file named `5 - Tailored Professional Statement and Career Highlights.md` using standard Markdown frontmatter and place it in the folder created for this job application.

### Step 7: Tailored Cover Letter (Human-in-the-Loop)
- Craft a Tailored Cover Letter using the breakdown from the job description, profile information, and tailored experience.
- Use the formatting guide below. Assume **Canadian formatting** rules and best practices for dates and addresses by default, unless otherwise specified.
- **QUALITY GUIDELINES (What Makes a Good Cover Letter)**:
  - **Personalized**: Customize the cover letter to the job and employer, incorporating key search terms and keywords from the job posting.
  - **Contextual**: Provide context for the resume (e.g., explaining employment gaps, specific project interests) without repeating content verbatim.
  - **Interest & Alignment**: Explicitly state why you are interested in the company and the position.
  - **Business Case**: Frame yourself as a "business case" solution, highlighting why you are the best candidate to solve their specific challenges.
  - **Core Skills**: Emphasize previously demonstrated core skills that directly map to the job's main requirements.
  - **Impactful & Concise**: Keep it short enough to maintain the recruiter's interest, but compelling enough to drive them to review your resume.
  - **Authentic Voice & Chaining**: Cross-reference `.agents/skills/personal-writing-style/references/vocabulary.md` and `profile.md`. Adopt the author's direct, pragmatic, and humble tone.
  - **Strict Anti-AI & Natural Phrasing**: Eliminate all words in the Banned AI-isms table (`delve`, `testament`, `furthermore`, `subsequently`, etc.). **NEVER** use book-writing em dashes (`—`) in cover letters; use natural commas, conjunctions, or separate short sentences.
  - **Dignity & Taboo Terminology**: **NEVER** use the words "survival job", "survival retail", or similar diminishing labels anywhere in resumes, cover letters, summaries, or application packages. Treat every role with professional dignity and genuine enthusiasm.
  - **Avoid Repetitive Physical Buzzwords**: Do not repeat words like "stamina" across headings, bullets, and summaries. Use contextual synonyms: *physical fitness, endurance, resilience, strength & safe material handling*.
  - **No Defensive Disclaimers**: In cover letters, never include apologetic or defensive preambles (e.g., cut *"Although my background is in X..."*). Lead with active transferable strengths.
  - **Direct Hierarchy Addressing**: Address cover letters directly to the singular decision maker (e.g., `Store Manager`) rather than generic committees.
- **HUMAN-IN-THE-LOOP**: If some details are needed to elaborate further, pause and ask the user questions. **Wait for the user's response.**
- Once complete, save it in a file named `6 - Tailored Cover Letter.md` using standard Markdown frontmatter and place it in the folder created for this job application.

#### Cover Letter Format Guide
- Profile's Name
- Profile's Address/Current Location, City, Province, Postal Code
- Profile's Cellphone number
- Profile's E-Mail Address
- Profile's LinkedIn URL AND/OR professional website's portfolio URL if present.

- *Current Date* (Canadian format)
- *Name of the Hiring Manager* (if present, otherwise placeholder "Hiring Committee")
- *Name of Organization/Company*
- *Address of Organization/Company* (Search for it or add a placeholder)
- *City, Province, Postal Code of the Organization/Company*
- Re: Title of Job or Posting (competition/reference number)

- To the Hiring Committee/Name of the HR Recruiter:
- **Introduction Paragraph (Max 300 characters)**:
  - Name of the position applied for.
  - Briefly state what impresses about the organization and the position.
  - Briefly introduce (list) the experience that makes the profile an excellent fit.
- **Main Body (1-4 paragraphs, Max 250 characters each)**:
  - Elaborate on the experiences introduced in the last sentence(s) of the intro.
  - Restrict each paragraph to one or a related set of experiences.
  - State the main point in the first sentence.
  - Elaborate and quantify/qualify in following sentences.
- **Conclusion and Closing Statements (Max 220 characters)**:
  - Summarize how relevant experience/skills match the JD.
  - Demonstrate knowledge about the organization’s best qualities.
  - Request a personal interview to discuss the position and qualifications.
- Sincerely,
- Profile's Name

**Tone**: Should be written in a similar tone to the rest of the resume and ideally longer than 4 paragraphs in total.

### Step 8: Market & Salary Assessment, Networking Targets, & Interview Prep
- **Market & Salary Assessment (Ontario Focus)**: Analyze the target seniority level. Evaluate the salary against current industry averages in Ontario, Canada (specifically Ottawa/Toronto market rates). If the job posting lists compensation, state whether it is Below Market, At Market, or Above Market. If unlisted, provide the expected regional range.
- **LinkedIn Networking Targets**: Identify 2-3 specific peer or leadership roles within the target company (e.g., "Director of Engineering", "Senior Team Lead") that the user should search for to establish connections.
- **Interview Prep**: Brainstorm possible interview questions and how to answer them according to the profile's experience using the STAR method.
- Save this in a file named `7 - Research Brief.md` using standard Markdown frontmatter and place it in the folder created for this job application.

### Step 9: Final Assessment
- Run a final assessment and matching score.
- Provide a summary of the relevant changes from the initial analysis to the tailoring process, and explain how it improves the profile's application for this Job Description.

### Step 10: Recruiter Persona Review
- After finalizing the tailored resume (Step 5) and cover letter (Step 7), dynamically construct a realistic "Recruiter Persona" tailored to the target company's industry and the specific role (e.g., a "Technical Recruiter at a high-growth SaaS startup" or "HR Director at a large retail chain").
- Act as this Recruiter Persona to conduct a critical and objective evaluation of the finalized job application.
- Structure this review and save it in a file named `8 - Recruiter Persona Review.md` using standard Markdown frontmatter in the folder created for this job application.
- The review must cover:
  - **Persona Profile**: Name, title, and target company/industry context.
  - **Strengths**: What parts of the application are most compelling to this recruiter.
  - **Weaknesses / Red Flags**: Any gaps, potential alignment issues, or areas of concern.
  - **Recommendations**: Concrete advice on how the candidate could improve the application further.
  - **Alignment Score**: A score from 1 to 100 on how likely this recruiter is to move the application to the interview stage.

---

### Step 11: 1-Pager Print-Ready HTML Resume Generation
- **Source of Truth Template**: Read `.agents/skills/job-tailoring/templates/resume-template.html` and `.agents/skills/job-tailoring/references/html-print-and-ats-specification.md`.
- **Target File**: Save as `./JOB Applications/[Company] - [Role]/[Company] - [Role] - Tailored Resume.html`.
- **Mandatory Formatting Guardrails**:
  1. **Strict 1-Page Layout**: Must fit completely on **exactly one page** when printed or exported to PDF (`@page { size: letter portrait; margin: 0.35in 0.45in; }`).
  2. **Zero Inline Styles**: `style="..."` attributes are **STRICTLY FORBIDDEN**. All styling must use the embedded master `<style>` classes from the template.
  3. **Zero `!important`**: Overrides using `!important` are forbidden.
  4. **Standardized Typography**: All body/general text (summaries, skills, bullets, education, availability) must strictly render at **`9.2pt`** with a uniform `1.30` line-height. Section titles at **`10.2pt`** (bold, uppercase). Name header at **`21pt`**.
  5. **Single-Line Synchronized Header**: Name + single-line contact bar (`white-space: nowrap; flex-wrap: nowrap; gap: 9px; font-size: 8.5pt;`) separated by dot spans.
  6. **ATS Compliance**: Standard semantic HTML structure, parseable plain text, no layout tables.
  7. **Template Isolation Invariant**: When applying post-generation fine-tuning, spacing, or CSS adjustments requested by the user, edit **ONLY** the generated HTML output. Never modify shared master template files in `templates/` unless explicitly instructed to update the master source.

---

### Step 12: 1-Pager Print-Ready HTML Cover Letter Generation
- **Source of Truth Template**: Read `.agents/skills/job-tailoring/templates/cover-letter-template.html`.
- **Target File**: Save as `./JOB Applications/[Company] - [Role]/[Company] - [Role] - Tailored Cover Letter.html`.
- **Mandatory Formatting Guardrails**:
  1. **Header Synchronization**: Use the exact same header markup, font sizes, gap spacing, and CSS classes as the resume so both documents share a synchronized visual identity.
  2. **Page Calibration**: Sized strictly for single-page printing (`@page { size: letter portrait; margin: 0.5in 0.45in; }`).
  3. **Voice Chaining & Natural Phrasing**:
     - Cross-reference `.agents/skills/personal-writing-style/references/vocabulary.md`.
     - Filter out all banned AI buzzwords (`delve`, `testament`, `furthermore`, `subsequently`, etc.).
     - **NEVER** use book-writing em dashes (`—`). Use natural commas, conversational conjunctions, or separate sentences.
  4. **Zero Inline Styles**: Prohibit `style="..."` attributes; use only class-based styles inside `<style>`.
  5. **Zero `!important`**: Prohibit `!important`.
  6. **Template Isolation Invariant**: Apply subsequent user edits only to the generated file, preserving `cover-letter-template.html` intact.


