from utils import (
    get_positive_float,
    convert_km_to_miles,
    convert_kg_to_pounds,
    display_results,
    ask_continue,
)


def main() -> None:
    """Run the conversion interaction loop."""
    while True:
        # Get distance in kilometers
        while True:
            try:
                km = get_positive_float("Enter distance in kilometers: ")
                break
            except ValueError as e:
                print(e)
        # Get weight in kilograms
        while True:
            try:
                kg = get_positive_float("Enter weight in kilograms: ")
                break
            except ValueError as e:
                print(e)
        # Perform conversions
        miles = convert_km_to_miles(km)
        pounds = convert_kg_to_pounds(kg)
        # Display results
        display_results(miles, pounds)
        # Ask to continue or exit
        if not ask_continue():
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
