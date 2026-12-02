# Safe installer

From a reviewed local checkout run python scripts/install.py --target codex --profile vision for preview. Add --apply only to install. Claude and Gemini are also supported. Existing unmanaged files are refused; managed files are backed up with a receipt. Rollback: python scripts/install.py --rollback PATH_TO_RECEIPT --apply. Do not pipe remote scripts directly to a shell. For other hosts copy the appropriate adapter manually.
