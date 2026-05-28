"""
Comprehensive examples of error handling in Python.

Run this file to see each scenario demonstrated.
"""

import contextlib
import logging
from contextlib import suppress


def basic_examples():
    # Basic try/except
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("Basic: Caught ZeroDivisionError - cannot divide by zero")

    # Converting bad input
    try:
        x = int("Hello")
    except ValueError:
        print("Basic: Caught ValueError - invalid literal for int()")


def multiple_excepts():
    # Catching multiple exceptions with separate handlers
    seq = [1, 2, 3]
    d = {"a": 1}
    try:
        # IndexError
        _ = seq[5]
        # KeyError (won't run since previous line raises)
        _ = d["b"]
    except IndexError as e:
        print("Multiple: Caught IndexError:", e)
    except KeyError as e:
        print("Multiple: Caught KeyError:", e)

    # Catching several exception types in one except
    try:
        int(None)
    except (TypeError, ValueError) as e:
        print("Multiple: Caught TypeError or ValueError:", type(e).__name__, e)


def else_finally_examples():
    # else runs when no exception occurs
    try:
        value = 5 + 5
    except Exception:
        print("ElseFinally: unexpected error")
    else:
        print("ElseFinally: No errors, value =", value)
    finally:
        print("ElseFinally: cleanup in finally always runs")


class MyCustomError(Exception):
    pass


def raising_and_chaining():
    # Raising a custom exception
    try:
        raise MyCustomError("Something went wrong in a custom way")
    except MyCustomError as e:
        print("Raising: Caught MyCustomError:", e)

    # Exception chaining: preserve original context
    try:
        try:
            int('not-an-int')
        except ValueError as orig:
            raise MyCustomError("Higher-level failure") from orig
    except MyCustomError as e:
        print("Chaining: Caught MyCustomError with __cause__:", e.__cause__)


def context_manager_examples(tmp_filename="nonexistent_file.txt"):
    # Using with/open and catching FileNotFoundError
    try:
        with open(tmp_filename, "r", encoding="utf-8") as f:
            data = f.read()
    except FileNotFoundError:
        print("Context: FileNotFoundError caught for", tmp_filename)

    # Using contextlib.suppress to ignore a chosen exception
    with suppress(FileNotFoundError):
        with open(tmp_filename, "r", encoding="utf-8") as f:
            _ = f.read()
    print("Context: suppress(FileNotFoundError) completed without raising")


def logging_and_reraise():
    # Configure logging to show the stack trace
    logging.basicConfig(level=logging.DEBUG)

    def worker(x):
        try:
            return 10 / x
        except Exception:
            logging.exception("logging_and_reraise: error in worker")
            # Re-raise to allow upstream handling after logging
            raise

    try:
        worker(0)
    except ZeroDivisionError:
        print("Logging: caught ZeroDivisionError after re-raise")


def assertions_and_validations():
    # Assertions are useful for internal sanity checks
    n = 5
    try:
        assert n > 0, "n must be positive"
    except AssertionError as e:
        print("Assertion:", e)
    else:
        print("Assertion: check passed")


def function_with_handling(data):
    # Example: handle errors inside functions and return sane defaults
    try:
        return int(data)
    except ValueError:
        return None


def demonstrate_all():
    print("--- basic_examples ---")
    basic_examples()
    print()
    print("--- multiple_excepts ---")
    multiple_excepts()
    print()
    print("--- else_finally_examples ---")
    else_finally_examples()
    print()
    print("--- raising_and_chaining ---")
    raising_and_chaining()
    print()
    print("--- context_manager_examples ---")
    context_manager_examples()
    print()
    print("--- logging_and_reraise ---")
    logging_and_reraise()
    print()
    print("--- assertions_and_validations ---")
    assertions_and_validations()
    print()
    print("--- function_with_handling ---")
    print("function_with_handling('123') ->", function_with_handling('123'))
    print("function_with_handling('abc') ->", function_with_handling('abc'))


if __name__ == "__main__":
    demonstrate_all()

    
    
