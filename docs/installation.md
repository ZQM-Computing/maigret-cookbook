# Installation and runtime prerequisites

## Offline pattern

The bundled Maigret site-hit fixture is normalized using Python's standard library. It requires no Maigret binary, account, network access, or live username:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Maigret 0.6.6

The README records Maigret 0.6.6 as a historical fleet version. The cookbook does not install or execute the upstream tool. Follow the exact-version installation instructions in the official [Maigret project](https://github.com/soxoj/maigret), verify the release/tag and Python requirements, and install in a dedicated virtual environment. Record the exact tag/commit and resolved dependencies before claiming reproducibility.

Use only a username you own or are authorized to research. Live site checks may process personal information and are subject to platform terms, rate limits, and false-positive behavior. Do not treat a presence result as identity proof.

**Status: offline fixture runnable; Maigret 0.6.6 installation and live checks remain unverified.**
