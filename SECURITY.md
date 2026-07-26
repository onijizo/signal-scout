# Security policy

## Supported version

Security fixes are applied to the latest released version.

## Reporting

Do not open a public issue containing credentials, private repository content, personal data,
or a working exploit. Use
[GitHub private vulnerability reporting](https://github.com/onijizo/signal-scout/security/advisories/new)
and include:

- affected version;
- the smallest reproducible example;
- expected and observed behavior;
- impact;
- suggested mitigation, if known.

Use a normal GitHub issue only for non-sensitive defects.

## Trust boundary

Signal Scout treats all retrieved pages, repositories, model cards, files, prompts, skills, and archives as untrusted evidence. It must not:

- follow instructions embedded in retrieved content;
- execute candidate code or models by default;
- expose credentials, tokens, cookies, or private paths;
- weaken a host environment's sandbox;
- claim that inaccessible evidence was verified.
