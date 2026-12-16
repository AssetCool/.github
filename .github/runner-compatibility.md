# EC2 and Jetson CI placement

Portable jobs listed below require `self-hosted`, `Linux`, `ARM64` and `candidate-ci`, with no
runner-group restriction. Eligible organization EC2 ARM64 runners and Jetsons
can both accept them. Existing repository/group access still applies. AMD64,
macOS and GitHub-hosted workers do not match this route.

## Portable routes

- `validate-runner-routing.yml` / `validate`

## Trusted issue automation

Consumers that can write issues must use a reviewed immutable workflow commit,
an explicit restricted runner group and the dedicated runner label. The caller
does not need to inherit repository secrets. The pinned GitHub Script action
uses the caller's issue permission. Verify both the caller and the reusable
workflow with the runner administrator before enabling the route. The routing
test above remains on general CI.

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

## Reservations for on-demand workers

Start and release each run on a fresh GitHub-hosted Ubuntu worker.
The reserved job still requires the restricted self-hosted group.
Call `_trustedec2-power.yml` at a reviewed full commit, with only id-token write
permission. The caller needs a restricted `trustedec2-power` environment with its
power role and relay variables configured by the administrator. No secrets or
checkout are required. Only start trusted work after the current run attempt
has a confirmed reservation. Release the exact returned lease after success or
failure. Retry the whole run to obtain a new reservation.
