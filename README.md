# pagecue

[![Tests](https://github.com/aymenyene/pagecue/actions/workflows/tests.yml/badge.svg)](https://github.com/aymenyene/pagecue/actions/workflows/tests.yml)

Catch missing HTML basics before publishing a page. Runs locally with Python 3.10+ and the standard library. No installation or network connection is needed after download.

![pagecue sample runs showing flagged and passing input](preview.svg)

## Quick start

[Download the source](https://github.com/aymenyene/pagecue/archive/refs/heads/main.zip), extract it and open a terminal in the project folder. On Windows you can use `py` instead of `python`.

```sh
python pagecue.py example.txt
python pagecue.py clean.txt
```

The first command deliberately reports findings. The second shows what a passing check looks like. Replace the filename with the path to your own UTF-8 HTML file. The checker leaves your input unchanged.

## Worked example

Input from [example.txt](example.txt)

```text
<html><title>Home</title>
<img id="a"><p id="a">
```

Terminal output

```text
Line 2 - image missing alt
Line 2 - repeated ID 'a'
Missing html lang
3 finding(s)
```

Add descriptive alt text for meaningful images and an empty alt attribute for decorative ones. Give every element a unique ID. Compare the [passing example](clean.txt).

## Scope

Check static HTML for missing page language, empty or missing title, missing image alt attributes and repeated IDs. Empty alt text is allowed for decorative images. This is a partial check and does not run JavaScript.

## Automation

```sh
python pagecue.py example.txt --json
```

On a valid invocation, standard output contains a JSON array of finding descriptions. Input errors go to standard error.

| Exit | Meaning |
| --- | --- |
| 0 | No findings |
| 1 | Review findings |
| 2 | Check arguments, input path or format |

## Help improve the checker

[Report a problem](https://github.com/aymenyene/pagecue/issues/new) or read the [contribution guide](CONTRIBUTING.md). Use fictional inputs to protect private information.

[MIT license](LICENSE)
