# pagecue

Check static HTML for missing page language, empty or missing title, missing image alt attributes and repeated IDs. Empty alt text is allowed for decorative images. This is a partial check and does not run JavaScript.

## Try it locally

Requires Python 3.10 or newer. No downloads, accounts or third-party packages needed.
Run these commands inside the extracted project directory.

```sh
python pagecue.py example.txt
python pagecue.py example.txt --json
python -m unittest -v
```

The example deliberately triggers findings. Replace example.txt with a UTF-8 input file.
The tool reads the file without modifying it. Exit codes are 0 for clean input, 1 for findings and 2 for input errors.
Use the JSON flag to integrate with other tools.

## Contributing

Include a small fictional input, the expected finding and a regression test with a proposed fix.
Avoid including private data in issue reports.

MIT licensed. See LICENSE.
