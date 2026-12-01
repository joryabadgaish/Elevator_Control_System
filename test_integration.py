
from pathlib import Path
import subprocess
import sys
import tempfile


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent
TEST_DIR = PROJECT_DIR / "test_cases"
MAIN_FILE = PROJECT_DIR / "main.py"

# Create the test directory if it does not exist
TEST_DIR.mkdir(exist_ok=True)


# Test cases: filename, input sequence, expected result, error type
TEST_CASES = [
    (
        "valid_single_destination.txt",
        "c o s2 v d m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_two_destinations.txt",
        "c o s1 s3 v d m a o v d m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_obstruction.txt",
        "c o s1 b o v d m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_repeated_obstruction.txt",
        "c o s2 b o b o v d m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_emergency.txt",
        "c o s3 v d m t z m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_repeated_emergency.txt",
        "c o s2 v d m t z m t z m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_second_floor_after_obstruction.txt",
        "c o s1 b o s3 v d m a o v d m a o x",
        "ACCEPTED",
        None
    ),
    (
        "valid_second_leg_events.txt",
        "c o s1 s3 v d m a o b o v d m t z m a o x",
        "ACCEPTED",
        None
    ),
    (
        "invalid_same_floor.txt",
        "c o s1 s1 v d m a o x",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_three_floors.txt",
        "c o s1 s2 s3 v d m a o x",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_syntax.txt",
        "c o s2 m a o x",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_missing_reset.txt",
        "c o s2 v d m t m a o x",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_premature_exit.txt",
        "c o s1 s3 v d m a o x",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_lexical.txt",
        "c o s2 k v d m a o x",
        "REJECTED",
        "Lexical Error"
    ),
    (
        "invalid_incomplete.txt",
        "c o s2 v d m",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_empty.txt",
        "",
        "REJECTED",
        "Syntax Error"
    ),
    (
        "invalid_trailing.txt",
        "c o s2 v d m a o x c",
        "REJECTED",
        "Syntax Error"
    )
]


# Create test files without overwriting existing files
def create_test_files():
    for filename, sequence, _, _ in TEST_CASES:
        file_path = TEST_DIR / filename

        if not file_path.exists():
            file_path.write_text(sequence, encoding="utf-8")

        elif file_path.read_text(encoding="utf-8").strip() != sequence:
            raise ValueError(
                f"Existing test file has unexpected content: {filename}"
            )


# Run the actual main program using an input file
def run_program(file_path):
    process = subprocess.run(
        [sys.executable, str(MAIN_FILE)],
        input=str(file_path) + "\n",
        capture_output=True,
        text=True,
        cwd=PROJECT_DIR,
        timeout=30
    )

    return process.stdout, process.stderr, process.returncode


# Verify the actual output
def verify_output(output, errors, return_code,
                  expected_result, expected_error):

    if return_code != 0 or errors.strip():
        return False

    if f"Result: {expected_result}" not in output:
        return False

    if expected_result == "ACCEPTED":
        return (
            "Generated Tokens:" in output
            and "Parse Tree:" in output
            and "(trip " in output
            and "<EOF>" in output
            and "Result: REJECTED" not in output
            and "Error Type:" not in output
        )

    if expected_result == "REJECTED":
        if "Parse Tree:" in output:
            return False

        if "Result: ACCEPTED" in output:
            return False

        if expected_error not in output:
            return False

        return True

    return False


# Run and display a single test result
def execute_test(name, file_path,
                 expected_result, expected_error):

    try:
        output, errors, return_code = run_program(file_path)

        passed = verify_output(
            output,
            errors,
            return_code,
            expected_result,
            expected_error
        )

        status = "PASS" if passed else "FAIL"

        print(f"[{status}] {name}")

        if not passed:
            print("Expected:", expected_result)
            print("Actual output:")
            print(output)

            if errors:
                print(errors)

        return passed

    except subprocess.TimeoutExpired:
        print(f"[FAIL] {name}: Execution timed out.")
        return False


# Main integration testing function
def main():

    print("=" * 65)
    print("         ELEVATOR CONTROL SYSTEM")
    print("        AUTOMATED INTEGRATION TESTING")
    print("=" * 65)

    create_test_files()

    passed_count = 0
    total_count = len(TEST_CASES) + 2

    # Test valid and invalid input sequences
    for filename, _, expected_result, expected_error in TEST_CASES:

        if execute_test(
            filename,
            TEST_DIR / filename,
            expected_result,
            expected_error
        ):
            passed_count += 1

    # Test file-related errors using temporary files
    with tempfile.TemporaryDirectory() as temp_dir:

        temp_path = Path(temp_dir)

        # Missing file test
        missing_file = temp_path / "missing_file.txt"

        if execute_test(
            "Missing input file",
            missing_file,
            "REJECTED",
            "File Error: Input file not found."
        ):
            passed_count += 1

        # Invalid UTF-8 encoding test
        invalid_encoding = temp_path / "invalid_encoding.txt"
        invalid_encoding.write_bytes(b"\xff\xfe\xfa")

        if execute_test(
            "Invalid file encoding",
            invalid_encoding,
            "REJECTED",
            "File Error: The file must use UTF-8 encoding."
        ):
            passed_count += 1

    # Display final test summary
    failed_count = total_count - passed_count

    print("\n" + "=" * 65)
    print("TEST SUMMARY")
    print("=" * 65)
    print(f"Total Tests : {total_count}")
    print(f"Passed      : {passed_count}")
    print(f"Failed      : {failed_count}")

    if failed_count == 0:
        print("\nFINAL STATUS: ALL TESTS PASSED")
    else:
        print("\nFINAL STATUS: SOME TESTS FAILED")

    print("=" * 65)

    return 0 if failed_count == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
