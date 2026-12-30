
from calendar_generator import parse_and_validate

print("Testing invalid JSON...")

try:
    parse_and_validate('{"day": "Monday", invalid json}')

except ValueError as error:
    print("Invalid JSON detected successfully!")
    print("Error:", error)

print("\nTesting missing required field...")

try:
    parse_and_validate(
        '[{"day":"Monday","type":"caption","topic":"AI","text":"Explore AI!"}]'
    )

except ValueError as error:
    print("Missing field detected successfully!")
    print("Error:", error)
