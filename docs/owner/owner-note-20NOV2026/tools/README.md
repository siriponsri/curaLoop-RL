# Offline package validation

Run from an environment that already has Python 3.10+ and `jsonschema >=4.21,<5`:

```bash
python tools/validate_package.py
```

Add `--write-report` only to write a fresh `audit/package_validation.json`. The script reads only this package, briefly creates/removes a symlink fixture where supported, and makes no network requests. No automatic dependency installation occurs. Its checks cover ten schema definitions, thirteen illustrative records, selected cross-field/refusal cases and resource arithmetic. It does not import either project, read scientific data, execute models, validate native PTP dossiers or test real MCP/GUI services.

The provided report is the observed package check, not an experimental result. Verify archive hashes against `SHA256SUMS.txt` after extraction when needed. This checker's examples do not constitute a general production security validator.
