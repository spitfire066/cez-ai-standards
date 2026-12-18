# Changelog

## 0.3.1

- Removed the `common` plugin, including its rules and skills. It only held placeholder content.

## 0.3.0

- frontend-react-vite: rule set 3.2.1. Locale files live in `src/i18n/locales/cs/<module>.json`. Rule set 3.2.0 (token optimization without behavior change). Step mechanics moved from always-applied `agent-pipeline.mdc` to the new on-request `pipeline-playbook.mdc`; skill descriptions shortened. The detailed rule change log moved from `rules/project-rules.mdc` to `plugins/frontend-react-vite/CHANGELOG.md`.

## 0.2.1

- Backend-dotnet: field names follow the project analyzers and existing code, otherwise `_camelCase`. A missing layer project is proposed and waits for approval. Logging uses placeholders, `IsEnabled` for expensive arguments (CA1873), and `LoggerMessage` when the path is hot or an analyzer requires it (CA1848). Tests are written with the production change. API design attaches to controllers and endpoints, logging to every C# file. A conflict with a project convention is named and asked about. The Sonar rule is removed.

## 0.2.0

- Backend-dotnet: English rules and skills from internal APIs (půjčovna region order, Sonar, 80 percent test coverage, Mapster, AutoMapper forbidden, changelog updated with the change, solution layout Api / Bal / Dal / Dto / UnitTest, DMN screen rules as the preferred authorization check, Sonar chapter describes how to scan, ask before adding an unknown or commercially licensed package).

- frontend-react-vite: example rules and skills replaced with the production rule set (agent pipeline, core stack, governance and security, review consent, API tracing, forms, routing and testing, React architecture) and pipeline skills (agent-orchestrator, solution-designer, implementation-agent, feature-implementation, test-agent, code-review-agent, rhf-zod-form, route-menu-integration). Topic ownership and the rule change log live in `rules/project-rules.mdc`.


## 0.1.0

- Initial marketplace structure with common, frontend and backend example plugins.
