# optool

A command line tool that uses the OpenPrescribing API to look up a drug's chemical
substance and report, for each month, the Integrated Care Board (ICB) that has
prescribed it most.

## Install

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
```

## Usage

Pass a 15 character BNF code:

```
uv run python optool.py 1304000H0AAAAAA
```

This prints the chemical name followed by the top ICB for each month.

Add `--weighted` to rank ICBs by items per patient (weighted by each ICB's total
list size) rather than by raw item count:

```
uv run python optool.py --weighted 1304000H0AAAAAA
```

## Development

```
just test      # run the tests
just lint      # check with ruff
just format    # format with ruff
```
