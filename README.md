# XRD Toolkit

One entry point for offline, single-file XRD tools. All three repositories are public; input data are processed locally in your browser.

**[Open the toolkit](https://andypeng09.github.io/xrd-toolkit/)**

| Tool | Use | Open |
|---|---|---|
| [XRD-FileConventor](https://github.com/ANDYPENG09/XRD-FileConventor) | Rigaku / Bruker / Jade format conversion | [Converter](https://andypeng09.github.io/xrd-toolkit/demos/fileconventor/) |
| [XRD-Scherrer](https://github.com/ANDYPENG09/XRD-Scherrer) | Domain size; isotropic Williamson–Hall; v1.1.0 | [Size analysis](https://andypeng09.github.io/xrd-toolkit/demos/scherrer/) |
| [XRD-PtCoOrdering](https://github.com/ANDYPENG09/XRD-PtCoOrdering) | Empirical relative index / calibrated long-range S; v1.1.0 | [Ordering analysis](https://andypeng09.github.io/xrd-toolkit/demos/ordering/) |

Related: [PEMFC electrochemistry workbench](https://andypeng09.github.io/PEMFC-Electrocatalyst-Activity-Analyzer/) · [BO experiment planner](https://github.com/ANDYPENG09/bayesian-optimization-electrocatalyst).

## Maintain the demo copies

Each analysis demo is a byte-identical copy of the source repository's standalone HTML. `demo-manifest.json` records its source commit and SHA-256. When updating a tool, copy its HTML here and update the manifest. CI checks file hashes and local navigation targets. The existing GitHub Pages branch configuration publishes the landing page and copies together; no application build or data service is needed. Keep the existing source/visibility settings.

MIT © 2026 Yu Peng. Each tool's source repository includes its license and methodology documentation.
