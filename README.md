# SWYNEX – Task 1: Specify Logic

## 1. Project objective
Specify the logic of the supplied simulated digital controller, document assumptions, and validate normal, missing-input, and constraint-violation cases. All supplied records are fictional practice data.

## 2. Source files and preservation
The original `practice-data.csv`, `data-dictionary.csv`, and `validation-template.csv` are preserved unchanged in `input/`. All generated files are written separately under `output/`.

The practice dataset contains 16 records and 6 fields. Field names are retained exactly as supplied: `case_id`, `reset`, `enable`, `input_a`, `input_b`, `expected_output`. The data dictionary describes the values as fictional practice values and asks that `case_id` be preserved as text.

## 3. Derived logic
From the supplied 16 records, the output is 1 only when reset=0, enable=1, input_a=1, and input_b=1.

**Boolean equation:** `Y = (~reset) AND enable AND input_a AND input_b`

The complete 16-row truth table is in `output/truth-table.csv`.

## 4. Clock and reset assumptions
- The supplied fields contain no clock signal and no state/memory field. The specified relationship is therefore treated as combinational; no clock edge or sequential timing behaviour is inferred.
- Reset is assumed active HIGH because every supplied record with reset=1 has expected_output=0.
- Reset has priority over enable and data inputs: when reset=1, output is 0.
- When reset=0, output is 1 only if enable, input_a, and input_b are all 1.
- Whether reset is synchronous or asynchronous is not established by the supplied files. It is intentionally left unspecified rather than claimed as a dataset fact.

## 5. Input validation policy
Each logic input (`reset`, `enable`, `input_a`, `input_b`) must be present and binary (0 or 1). Missing values and values outside {0,1} are rejected. The tool does not silently replace missing or invalid values with 0. A rejected input has no computed logic output.

## 6. Validation and results
Run `python scripts/validate_controller.py` from this project directory.

- `output/practice-validation.csv` compares the derived equation against all 16 supplied expected outputs.
- `output/validation-results.csv` records the three required task cases: normal input, missing input, and constraint violation. PASS for the latter two means the invalid input was correctly rejected, not that a Boolean output was generated.
- Console output from the run can be saved as evidence in `evidence/validation-run.txt`.

## 7. Reproduction steps
1. Keep the three original CSVs in `input/`.
2. Use Python 3 (standard library only).
3. Run `python scripts/validate_controller.py`.
4. Review the generated CSVs in `output/` and the run log in `evidence/`.

## 8. Limitations
- The task data is synthetic and does not represent a real controller or client system.
- The dataset supports the Boolean input/output relationship and active-HIGH reset assumption, but does not define reset synchronization, clock frequency, setup/hold timing, propagation delay, or sequential behaviour.
- Missing/invalid-input rejection is a documented validation policy for this exercise; it is not specified as a hardware feature in the supplied dataset.
- No RTL simulation, synthesis, timing analysis, or physical implementation is claimed in this task output.
