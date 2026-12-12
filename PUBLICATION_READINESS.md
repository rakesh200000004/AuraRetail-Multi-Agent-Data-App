# AuraRetail Public Release & Submission Readiness

## Current status
- Source archive reviewed and extracted into a clean release candidate.
- Python cache artifacts excluded.
- All JSON, CSV, and SVG files parsed successfully.
- Public documentation and evidence were sanitized to remove private IP and service-account identifiers.
- MCP extension template now explicitly marks all three tools with `readOnlyHint: true` and `idempotentHint: true`.
- Seven archive-only tests passed during this review.
- The full 11-test suite and 40-cart demo could not be freshly rerun from this ZIP alone because it does not include the sibling Project 1–5 workspace files. The supplied evidence records an earlier 11/11 pass and 40-cart evaluation; treat those as historical evidence.
- Four screenshot files referenced by the original Medium draft were not included in the uploaded ZIP. They have been removed from the draft rather than represented as available. The architecture diagram is supplied in SVG and PNG.

## External publication status
- GitHub repository: not created or pushed by this review.
- Medium article: draft only; not published.
- SkillVille form: not submitted.
- Cloud resources: untouched. No cleanup or database mutation performed.

## Remaining external actions
1. Create the public GitHub repository `auraretail-skillville-extension` under the account owner.
2. Replace `[GITHUB_REPO_URL]` and `[GITHUB_SKILL_URL]` in README and blog with the real public URLs.
3. Push the reviewed source package after owner approval.
4. Paste the final blog into Medium, upload `docs/images/extension_architecture.png`, and publish after owner approval.
5. Verify the public repo, Skill URL, and Medium URL, then submit the SkillVille form after owner approval.

## Important boundaries
- The Cloud Run service remains IAM-authenticated; do not make it public.
- Do not execute optional BigQuery extension view SQL or cart-rescue mutation procedures.
- Do not run `Project04-AlloyDB-Lakehouse/infra/99_cleanup.sh` without separate approval.
