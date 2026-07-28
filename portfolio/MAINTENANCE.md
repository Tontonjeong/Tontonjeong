# Portfolio Maintenance

This directory keeps the public GitHub profile and the Notion portfolio synchronized without regenerating completed case studies.

## Incremental update order

1. Read `portfolio_registry.yaml`.
2. Compare the current public repository list with registered repository URLs.
3. Inspect only new or materially changed repositories, Pages, Notion pages, papers, code, and evidence.
4. Classify the item by its core engineering problem, not by one tool name.
5. Decide its portfolio status.
6. Verify contribution, evidence, validation status, and limitations.
7. Update the smallest affected GitHub and Notion sections.
8. Run `python portfolio/scripts/audit_portfolio.py`.
9. Append a dated entry to `portfolio_audit_log.md`.

## Domain selection

Assign one primary domain:

1. FPGA · RTL · Digital Verification
2. Radar · Biomedical Signal Processing
3. Biomedical AI · Embedded Sensing
4. Embedded Systems · Edge Vision
5. Defense Systems Engineering

Cross-domain work receives one primary domain and optional related links. Do not duplicate a project to increase the apparent project count.

A new domain is justified only when at least two related, independently evidenced projects form a distinct job-relevant capability and the existing domains would make the engineering identity less clear.

## Portfolio status

- `Representative Project` — visible on the profile and main Notion domain section
- `Supporting Project` — linked in a domain detail or supporting-work section
- `Coursework / Case Study` — explicitly educational
- `Archive Only` — retained in GitHub but excluded from the hiring portfolio
- `Excluded` — insufficient relevance, quality, contribution clarity, or evidence
- `Embargoed` — not named, hinted at, linked, or counted until the rights holder explicitly approves public disclosure

The public registry contains no row for a current restricted project. Restricted names and assets remain outside this repository.

## Evidence vocabulary

- `Source Available`
- `Documented`
- `Implemented`
- `Executed`
- `Simulated`
- `Synthesized`
- `Measured`
- `Published`
- `BLOCKED`
- `Not reported`

Never replace a weaker status with a stronger one without a public artifact. A hardware photograph establishes setup/prototype presence, not accuracy, synchronization quality, latency, or clinical validity.

## Contribution rule

Add three to six contribution bullets only when supported by source history, authorship, reports, or explicit author confirmation. Otherwise use:

> Contribution details require author confirmation.

Separate recovered author work, team work, provided code, vendor libraries, reconstruction, and portfolio documentation.

## New project checklist

- Repository name, visibility, README, code, and run path checked
- Pages and Notion links checked
- Core engineering problem and primary domain selected
- Representative/supporting/coursework/archive/excluded decision recorded
- My Contribution evidence checked
- Source/Executed/Simulated/Synthesized/Measured states separated
- Numerical claims traced to logs, CSV, waveforms, reports, or scripts
- Limitations written
- Duplicate registration prevented
- Registry and audit log updated

## New publication checklist

- Exact title and author order verified from the paper
- First-author/co-author status verified
- Venue/year/DOI/pages included only when visible in a public source
- Related domain and project linked
- Submission/acceptance/publication states not mixed
- Public distribution permission checked

## GitHub–Notion synchronization

Keep these values identical:

- project name and primary domain
- contribution boundary
- technologies and implementation scope
- numerical result plus evaluation condition
- validation status
- repository, KO Pages, EN Pages, Notion, and publication URLs
- limitations

The GitHub profile stays concise. Detailed architecture, formulas, code maps, result interpretation, and reproduction steps remain in repositories, Pages, or Notion child pages.

## Restricted-disclosure rule

User-designated restricted work must not appear as a title, placeholder, count, image, code name, achievement, role, or future-work hint. Do not infer that permission has changed. When approval is explicitly granted, process it as a new project from source review onward.

## Manual checks

- GitHub profile status message
- Pinned repository order
- Notion public-sharing state and public URL
- Paper distribution permission
- Contribution details not assigned by available sources
- GitHub Actions account/billing availability
