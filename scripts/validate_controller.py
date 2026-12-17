
"""Validate the synthetic SWYNEX digital-controller practice dataset.

Logic:
    Y = (not reset) AND enable AND input_a AND input_b

Input policy:
    All four inputs must be binary values (0 or 1).
    Missing or invalid inputs are rejected.
"""

from pathlib import Path
import csv


# --------------------------------------------------
# 1. Define project folders and input files
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

SOURCE = ROOT / "input" / "practice-data.csv"
TEMPLATE = ROOT / "input" / "validation-template.csv"
OUT = ROOT / "output"

OUT.mkdir(exist_ok=True)

FIELDS = ["reset", "enable", "input_a", "input_b"]


# --------------------------------------------------
# 2. Digital controller logic and input validation
# --------------------------------------------------

def controller_output(values):

    # Check that every input is either 0 or 1.
    for field in FIELDS:
        value = values.get(field)

        if value not in (0, 1):
            raise ValueError(
                f"{field} must be 0 or 1; received {value!r}"
            )

    # Implement the Boolean logic.
    result = (
        (values["reset"] == 0)
        and (values["enable"] == 1)
        and (values["input_a"] == 1)
        and (values["input_b"] == 1)
    )

    return int(result)


# --------------------------------------------------
# 3. Read and validate all practice records
# --------------------------------------------------

with SOURCE.open(
    newline="", encoding="utf-8-sig"
) as file:

    rows = list(csv.DictReader(file))

results = []

for row in rows:

    # Convert CSV input values into integers.
    values = {
        field: int(row[field])
        for field in FIELDS
    }

    # Calculate the controller output.
    observed = controller_output(values)

    # Read the expected output.
    expected = int(row["expected_output"])

    # Compare expected and observed outputs.
    results.append({
        "case_id": row["case_id"],
        "expected_output": expected,
        "observed_output": observed,
        "pass_fail": (
            "PASS" if expected == observed else "FAIL"
        )
    })


# --------------------------------------------------
# 4. Save practice validation results
# --------------------------------------------------

with (OUT / "practice-validation.csv").open(
    "w", newline="", encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=list(results[0].keys())
    )

    writer.writeheader()
    writer.writerows(results)


# --------------------------------------------------
# 5. Define additional validation test inputs
# --------------------------------------------------

test_inputs = {
    "T01": {
        "reset": 0,
        "enable": 1,
        "input_a": 1,
        "input_b": 1
    },

    "T02": {
        "reset": 0,
        "enable": 1,
        "input_a": 1,
        "input_b": None
    },

    "T03": {
        "reset": 0,
        "enable": 1,
        "input_a": 2,
        "input_b": 1
    }
}


# --------------------------------------------------
# 6. Execute the additional validation cases
# --------------------------------------------------

with TEMPLATE.open(
    newline="", encoding="utf-8-sig"
) as file:

    test_cases = list(csv.DictReader(file))

validation = []

for test in test_cases:

    test_id = test["test_id"]
    values = test_inputs[test_id]

    # Define the expected behavior.
    if test_id == "T01":
        expected = "Output = 1"
    else:
        expected = "Reject input; do not compute output"

    # Run the test and handle invalid inputs.
    try:
        observed_value = controller_output(values)
        observed = f"Output = {observed_value}"

    except ValueError as error:
        observed = f"Rejected: {error}"

    # Determine whether the test passed.
    if test_id == "T01":
        passed = observed == expected
    else:
        passed = observed.startswith("Rejected:")

    validation.append({
        "test_id": test_id,
        "test_case": test["test_case"],
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": (
            "Valid binary inputs; truth-table equation evaluated"
            if test_id == "T01"
            else observed
        )
    })


# --------------------------------------------------
# 7. Save additional validation results
# --------------------------------------------------

with (OUT / "validation-results.csv").open(
    "w", newline="", encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=list(validation[0].keys())
    )

    writer.writeheader()
    writer.writerows(validation)


# --------------------------------------------------
# 8. Display execution summary
# --------------------------------------------------

practice_passed = sum(
    result["pass_fail"] == "PASS"
    for result in results
)

validation_passed = sum(
    result["pass_fail"] == "PASS"
    for result in validation
)

print(f"Practice records checked: {len(results)}")
print(f"Practice records passed: {practice_passed}")

print(
    f"Task validation cases passed: "
    f"{validation_passed}/{len(validation)}"
)

print(
    "Outputs: output/practice-validation.csv, "
    "output/validation-results.csv"
)
