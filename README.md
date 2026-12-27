# XRD Toolkit

One entry point for offline, single-file XRD tools. All three repositories are public; input data are processed locally in your browser.

**[Open the toolkit](https://andypeng09.github.io/xrd-toolkit/)**

The hosted demos are pinned snapshots. For quantitative analysis use the standalone sources. The ordering demo in v1.1.0 swaps the center and width in its single-peak Jacobian. The [v2.0.0 standalone implementation](https://github.com/ANDYPENG09/XRD-PtCoOrdering) fixes this. In the legacy converter write `0.5` with the leading zero, since `.5` can be read as `5`. Verify the sample and values before export.

| Tool | Use | Open |
|---|---|---|
| [XRD-FileConventor](https://github.com/ANDYPENG09/XRD-FileConventor) | Rigaku / Bruker / Jade format conversion | [Converter](https://andypeng09.github.io/xrd-toolkit/demos/fileconventor/) |
| [XRD-Scherrer](https://github.com/ANDYPENG09/XRD-Scherrer) | Domain size; isotropic Williamson–Hall; v1.1.0 | [Size analysis](https://andypeng09.github.io/xrd-toolkit/demos/scherrer/) |
| [XRD-PtCoOrdering](https://github.com/ANDYPENG09/XRD-PtCoOrdering) | Empirical relative index / calibrated long-range S; v1.1.0 | [Ordering analysis](https://andypeng09.github.io/xrd-toolkit/demos/ordering/) |

Related: [PEMFC electrochemistry workbench](https://andypeng09.github.io/PEMFC-Electrocatalyst-Activity-Analyzer/) · [BO experiment planner](https://github.com/ANDYPENG09/bayesian-optimization-electrocatalyst).

## Maintain the demo copies

Each demo must match the standalone HTML at the source commit recorded in `demo-manifest.json`. Copy only reviewed commits. For example, with the ordering repository checked out alongside this one, run these commands from the toolkit root.

```bash
commit="$(git -C ../XRD-PtCoOrdering rev-parse HEAD)"
git -C ../XRD-PtCoOrdering cat-file blob "$commit:index.html" > demos/ordering/index.html.new &&
  mv demos/ordering/index.html.new demos/ordering/index.html
echo "$commit"
shasum -a 256 demos/ordering/index.html
```

Enter the printed commit and hash in the corresponding manifest record. Update version labels, capabilities and any warnings on this page and in `index.html`.

```bash
python3 scripts/check_demos.py
python3 -O -m unittest discover -s tests -v
python3 scripts/check_demos.py --sources ..
```

The first two commands run in CI. They verify local hashes, source names and ID format, manifest coverage, and links. The optional third command compares each demo byte-for-byte against the pinned Git blob in the sibling source clones. It needs Git with `--no-lazy-fetch` and all three historical commits available locally. A shallow checkout can lack these objects. No app build or data service is needed.

MIT © 2026 Yu Peng. Each tool's source repository includes its license and methodology documentation.
