# AI Development Standards

Starter repository for a private Cursor Team Marketplace.

## Setup
1. Extract the archive into the root of your GitLab repository (including hidden directories).
2. Review and adapt the example rules and skills to your engineering standards.
3. Commit and push. In Cursor Dashboard, locate Plugins & MCPs and Import from Repo, if available for your plan and GitLab instance.
4. Install common, frontend-react-vite or backend-dotnet in a pilot workspace and verify rule activation and skill discovery.

The manifests are a starter proposal; compatibility with your Cursor version, GitLab authentication, update behavior and private marketplace must be verified before rollout. Rules are guidance, not enforcement. Common rules use alwaysApply. In frontend-react-vite, `core-stack`, `governance-security`, `agent-pipeline` and `review-consent` use alwaysApply; the other rules load by globs or agent-directed selection. Backend rules use agent-directed selection. Check actual behavior in Cursor.

## Governance
Use merge requests, review and version bumps for changes. Configure real GitLab group names in CODEOWNERS before enabling approval policies. The CI job validates basic repository consistency, not Cursor runtime compatibility.
