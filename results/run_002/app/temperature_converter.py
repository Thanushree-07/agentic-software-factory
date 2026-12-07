import sys
import utils

def main() -> None:
    """Entry point for the temperature conversion script.

    Parses arguments, performs conversion, and prints the result.
    Errors are printed to stderr and cause exit status 1.
    """
    try:
        value, unit = utils.parse_args(sys.argv[1:])
        if unit == "C":
            converted = utils.c_to_f(value)
            target = "F"
        else:
            converted = utils.f_to_c(value)
            target = "C"
        result = utils.format_result(value, unit, converted, target)
        print(result)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)

def run() -> None:
    """Simple wrapper to allow ``python -m temperature_converter`` execution."""
    main()

if __name__ == "__main__":
    run()
