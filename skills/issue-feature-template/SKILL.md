---
name: issue-feature-template
description: Provide a reusable GitHub feature-request template, draft a feature issue from notes and repository context, or preview and submit it to GitHub. Use for feature issue templates, drafting, and submission for EMR or similar software projects; ask the user to select Template only, Draft, or Submit when the mode is unspecified.
---

# Issue Feature Template

Use this single skill for feature-request templates, drafting, and submission. Use [references/feature-request-template.yaml](references/feature-request-template.yaml) as the source of truth for field order and labels. No other feature-issue skill is required.

## Select the Type

Use the mode explicitly requested by the user or clearly expressed by their action:

- **Template only**: Show the blank reusable GitHub issue-form YAML.
- **Draft**: Turn feature details into a completed, copy-ready issue without publishing it.
- **Submit**: Prepare a complete preview and, after confirmation, create a GitHub issue.

If the type is missing or intent is ambiguous, ask before producing mode-specific output. Use `request_user_input_async` when available with the question "Which type do you want?" and these exact selectable options, in this order: `Template only`, `Draft`, `Submit`. Do not mark an option as recommended or treat a preselection as an answer. If no selectable input tool is available, show a numbered list of the same options and ask the user to choose. Wait for their answer; do not assume a mode. Preserve supplied feature details and do not ask again when the mode is known.

## Template only

Read the reference YAML and return it in a fenced `yaml` code block. Return only the template unless the user asks for explanation or modification. Keep it blank and reusable, with Estimated Size defaulting to Medium (`default: 1`). If the user requests a populated YAML form, preserve its schema, populate textarea `attributes.value`, and set the dropdown default to the recommended size's zero-based index.

## Draft

1. Read the user's notes, related code, screenshots, issue links, or change requests. Inspect relevant repository files when needed to reflect actual behavior.
2. Identify the user need and complete every section below. Preserve technical terminology and scope; do not invent requirements or materially expand acceptance criteria.
3. Ask only for critical missing information. For minor gaps, make the smallest reasonable assumption and label it outside the copy-ready issue body.
4. Return the title prefixed with `[Feature]:` and the copy-ready Markdown body below.

### Field Guidance

- **Problem / Use Case**: Explain who is affected, when the problem occurs, and the workflow pain or missing capability.
- **Proposed Solution**: Describe expected behavior and user flow. Include permissions, validation, compatibility, or other constraints only when relevant to the supplied scope.
- **Impact**: State the practical benefit for users, operations, reporting, performance, security, or patient safety when supported by context. Keep inferred benefits modest.
- **Acceptance Criteria**: Write observable, verifiable outcome-based checklist items. Usually 3 to 5 items are enough; preserve additional requirements when needed. Avoid vague criteria such as "works correctly."
- **Estimated Size**: Recommend one value using the sizing guidance below.

Keep writing concise and product-focused. Mention implementation details only when they affect scope, risk, or acceptance criteria.

### Issue Body

```markdown
## Problem / Use Case

{problem}

## Proposed Solution

{proposal}

## Impact

{impact}

## Acceptance Criteria

- [ ] {criterion}

## Estimated Size

{Small | Medium | Large | Epic}
```

## Estimated Size

- **Small**: Localized change with minimal logic, no schema change, and limited testing.
- **Medium**: Multiple code paths or roles, moderate validation, authorization, or UI changes, and additional tests.
- **Large**: Cross-module changes, migrations, complex permissions, integrations, or substantial regression testing and rollout needs.
- **Epic**: Broad initiative that should be split into multiple issues or phases.

For YAML forms, keep options ordered Small, Medium, Large, Epic and use default indices 0, 1, 2, 3 respectively. A blank template defaults to Medium.

## Submit

1. Resolve the target repository from the user's request, current Git remote, or connected GitHub context. Ask only if it remains ambiguous.
2. Prepare or refine the issue using the Draft guidance. Convert completed form values to Markdown; never submit issue-form YAML as an issue body.
3. Search open issues for the proposed title and close variants. If a likely duplicate exists, show its link and ask whether to continue. Do not create a duplicate automatically.
4. Verify requested labels exist. Use `enhancement` when available. Do not create missing labels without explicit authorization.
5. Show one complete final preview containing repository, title, labels, and the entire Markdown body. Complete this work before requesting approval.
6. Obtain explicit confirmation of the exact preview before creating the issue. Selecting Submit authorizes preparation; it does not approve unseen final content. If the user has already explicitly approved that exact preview in this session, proceed without asking again. When asking, explain that this skill requires confirmation because issue creation writes to GitHub.
7. Create the issue through the connected GitHub app when available. Use authenticated `gh issue create` when no connector can perform the operation. For multiline CLI bodies, write the exact Markdown to a temporary file and pass `--body-file`.
8. Verify the returned issue number, title, repository, and URL, then return the issue link and a concise summary.

Keep GitHub operations read-only until the exact preview is approved. Never expose credentials or edit, close, or delete an existing issue as part of this workflow. If creation fails or returns an uncertain result, preserve the preview and check whether the issue was created before retrying; do not repeatedly create issues.
