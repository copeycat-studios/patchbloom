![PatchBloom — See your Git history grow](banner.png)

# PatchBloom

Turn a local repository into a release timeline you can open offline. Find tagged commits at a glance and hover over a bar to see how many commits landed that day.

### Quick start

With Python 3.9+ and Git on your PATH, run this from the PatchBloom folder.

```sh
python patchbloom.py . --out timeline.html
python patchbloom.py ../another-repo --limit 300 --out project.html
```

Open the resulting file in a browser. Choose a fresh filename each time to protect previous reports.

The chart groups commits reachable from HEAD by author date, skipping inactive days. The list follows Git log order. The default window is 150 commits, with a maximum of 1,000. Several tags on one commit count as one tagged commit.

Everything runs locally. Review the folder name, commit subjects, hashes and tags before sharing a report. They may contain private information.

### License

CopeyCat Studio • [CCL 1.0](LICENSE.txt) • Source available. AI training requires permission. Banner and branding are excluded.
