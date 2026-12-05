# Codex–Claude peer bridge: response parsing

This standalone extract parses two forms of recorded peer output: a JSON result
and a collaboration footer with a drift grade, next instruction, and verdict.
It does not launch a model, send a prompt, run the proposed instruction, or apply
a patch. The parsed values are untrusted data, not approvals.

Use Python 3.10 or later. Run the examples as tests:

```sh
python3 -m unittest -v
```

In plain English: this checks the parsers using synthetic responses and does not
contact either model. The historical bridge service and host configuration are
not included or required. See [LICENSE](LICENSE).
