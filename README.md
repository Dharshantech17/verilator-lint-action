# Verilator Lint Action

Custom GitHub Action for linting SystemVerilog files.

## Inputs

- files
- severity

## Output

JSON lint report.

## Example

```yaml
uses: Dharshantech17/verilator-lint-action@v1

with:
  files: "top.sv alu.sv"
  severity: warning
