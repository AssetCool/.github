# EC2 and Jetson CI placement

Portable jobs listed below require `self-hosted`, `Linux` and `ARM64`, with no
runner-group restriction. Eligible organization EC2 ARM64 runners and Jetsons
can both accept them. Existing repository/group access still applies. AMD64,
macOS and GitHub-hosted workers do not match this route.

## Portable routes

- `validate-runner-routing.yml` / `validate`

Shared issue-workflow callers use the existing optional empty `runner-group`
input and explicit ARM64 labels. Workflow events, trust/fork guards, token
permissions, commands, runtime/image pins, artifacts and failure propagation
retain their existing contracts. A label match is scheduling eligibility; it
does not prove a worker has the tools, capacity or kernel features for a job.

## Verification and remaining boundaries

Before readiness, validate workflow syntax with the repository's actionlint
configuration and run the affected routing/trust regressions and final-revision
CI. Confirm the actual worker in the resulting job details:

```sh
gh api repos/AssetCool/REPOSITORY/actions/runs/RUN_ID/jobs \
  --jq '.jobs[] | {name, runner_name, labels, conclusion}'
```

Replace `REPOSITORY` and `RUN_ID` with this repository and the observed run ID.
A successful selector check is not native execution evidence. A missing,
cancelled or skipped required check remains outstanding. Source integration,
deployment and hardware/operator acceptance remain separate.

No runner registration, group access, host package, deployment, publisher or
privileged approval configuration is changed by this placement update.
