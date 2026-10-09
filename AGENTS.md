# Workspace Behavioral Guidelines

## 1. Git Workflow Scoping Constraint
- **Core vs. Non-Core Requests**:
  - The Git branch-commit-merge-publish-purge workflow applies **strictly to repository core modifications** (e.g., changes to `.agents/skills/`, shared templates, repository configurations, or `README.md`).
  - For non-core user requests (e.g., tailoring specific job applications in `JOB Applications/`, scratch analyses, or one-off artifacts), **DO NOT execute the Git workflow**. Keep generated files strictly in the workspace working directory.

## 2. Template Isolation Invariant
- When the user requests visual, CSS, margin, or layout fine-tuning for a specific resume or cover letter HTML instance, **modify only the target document**. Never alter master templates in `.agents/skills/job-tailoring/templates/` unless the user explicitly directs an update to the master source.
