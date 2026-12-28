# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: schema constraints dropped before generation, model reply never validated, fictional data is a prompt request with no personal data scan, context interpolated into the system prompt, scaling clones names and emails, SQL identifiers unquoted with table name flowing from the schema filename, CSV formula injection not neutralised, silent overwrite. Do not seed production-like systems or treat output as proof that real personal data is absent.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
