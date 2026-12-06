# template_meta
# template_version: "2.86.5"
# template_path: "workspaces/mifos-x/mifos-x-field-officer-app/plan-layer/PLANS_INDEX.md"
# last_modified: "2026-03-20"

# Plans Index

> **Purpose**: Registry of all saved implementation plans.
> **Auto-updated**: Plans are added/updated by `/gap-planning-project` commands.

---

## Active Plans

| ID | Status | Scope | Tasks | Created | Path |
|:---|:------:|-------|:-----:|---------|------|
| permission-releases-261206-001 | Planned | full (all 396 field-app permissions, Release 1 = field officer) | 29 stories / 5 epics (MIFOSAC-824…856), 57 existing tickets mapped, versions Field Operations 1.0 (31 Dec 2026, field officer in Mifos X) to 1.4 (Apr 2027) | 2026-12-06 | plans/PLAN-permission-releases-261206-001.md (+ permission-release-map.tsv, existing-ticket-release-map.tsv) |
| design-features-data-table-260305-001 | Ready | data-table | 12 | 2026-03-05 | plans/PLAN-design-features-data-table-260305-001.md |

---

## Plan ID Convention

```
{scope}-{YYMMDD}-{SEQ}

Scopes:
- full           → Full project plan
- {feature}      → Feature-specific plan
- {layer}        → Layer-specific plan
- design-features-{flow} → Feature generation from flow
- impl-{flow}    → Source implementation for flow
- impl-{feature} → Source implementation for feature
- user-flows     → User flow alignment plan
```

---

## Commands

```bash
# List all plans
/gap-planning-project list

# View current/latest plan
/gap-planning-project plan current

# View specific plan
/gap-planning-project plan {ID}

# Implement a plan
/gap-implement-project plan {ID}

# Check plan progress
/gap-analysis-project plan {ID}
```
