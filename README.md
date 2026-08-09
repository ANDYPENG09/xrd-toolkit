# XRD Toolkit

A central showcase for a set of **offline, single-file, zero-dependency HTML tools**
for powder X-ray diffraction (XRD) data analysis, by PENG (Andy Peng).

Served by GitHub Pages: **https://andypeng09.github.io/xrd-toolkit/**

## Tools

| Tool | Purpose | Status |
|---|---|---|
| [XRD-FileConventor](https://github.com/ANDYPENG09/XRD-FileConventor) | XRD data format conversion | Public · [live demo](demos/fileconventor/) |
| [XRD-Scherrer](https://github.com/ANDYPENG09/XRD-Scherrer) | Crystallite size (Scherrer + PtCo 220 empirical) | Public |
| [XRD-PtCoOrdering](https://github.com/ANDYPENG09/XRD-PtCoOrdering) | PtCo L1₀ ordering degree + (200)/(002) deconvolution | Public |

## Structure

```
index.html                 — showcase landing page (this page)
demos/fileconventor/       — live demo copy of the public FileConventor tool
```

## Notes

- All processing runs locally in the browser; no data is uploaded.
- All three tools are public. FileConventor ships with a live demo here;
  Scherrer and PtCoOrdering are available from their repositories.
- Each tool is MIT-licensed. See the individual repositories for their
  `LICENSE` and `LICENSE_AUDIT.md`.

## License

MIT © 2026 PENG (Andy Peng)
