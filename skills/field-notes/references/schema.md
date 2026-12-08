# Field Notes TSV Schema

```tsv
time	phase	decision	reason	evidence	result
2026-12-07T23:00:00-06:00	plan	Use single handoff skill	Avoid duplicating resume-note schema	interrogate-plan check	accepted
```

## Column Definitions

- `time`: ISO-8601 timestamp (e.g., `2026-12-07T23:00:00-06:00`).
- `phase`: Workflow phase (`plan`, `investigate`, `test`, `implement`, `verify`, `prune`).
- `decision`: Concise summary of the choice or step taken.
- `reason`: Why this choice was made (or why a checklist step was skipped).
- `evidence`: File path, `file:line`, or command + exit code observed.
- `result`: Outcome (`accepted`, `rejected`, `passed`, `failed`, `skipped`, `blocked`).
