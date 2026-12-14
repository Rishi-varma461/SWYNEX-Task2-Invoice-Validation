
import csv
import sys
from pathlib import Path
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

INPUT_FILE = "parsed_invoices.csv"
OUTPUT_FILE = "validated_invoices.csv"
LOG_FILE = "validation_errors.log"

FIELDS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]

OUTPUT_FIELDS = FIELDS + [
    "subtotal",
    "tax_amount",
    "invoice_total"
]


def main():
    input_file = Path(
        sys.argv[1] if len(sys.argv) > 1 else INPUT_FILE
    )

    valid_rows = []
    errors = []

    if not input_file.exists():
        errors.append(f"Input file not found: {input_file}")

    else:
        try:
            with input_file.open(
                "r", newline="", encoding="utf-8-sig"
            ) as file:

                reader = csv.DictReader(file)

                if reader.fieldnames != FIELDS:
                    errors.append("CSV header does not match expected fields.")

                else:
                    for row_number, row in enumerate(reader, start=2):
                        try:
                            if None in row:
                                raise ValueError("Extra columns found")

                            for field in FIELDS:
                                if not row[field] or not row[field].strip():
                                    raise ValueError(
                                        f"Missing value: {field}"
                                    )

                            quantity = int(row["quantity"])

                            if quantity <= 0:
                                raise ValueError(
                                    "Quantity must be greater than zero"
                                )

                            unit_price = Decimal(row["unit_price"])
                            tax_rate = Decimal(row["tax_rate"])

                            if not unit_price.is_finite() or unit_price < 0:
                                raise ValueError("Invalid unit_price")

                            if not tax_rate.is_finite() or tax_rate < 0:
                                raise ValueError("Invalid tax_rate")

                            subtotal = Decimal(quantity) * unit_price
                            tax_amount = (
                                subtotal * tax_rate / Decimal("100")
                            )

                            invoice_total = subtotal + tax_amount

                            money = Decimal("0.01")

                            subtotal = subtotal.quantize(
                                money, rounding=ROUND_HALF_UP
                            )
                            tax_amount = tax_amount.quantize(
                                money, rounding=ROUND_HALF_UP
                            )
                            invoice_total = invoice_total.quantize(
                                money, rounding=ROUND_HALF_UP
                            )

                            result = dict(row)
                            result["quantity"] = str(quantity)
                            result["subtotal"] = str(subtotal)
                            result["tax_amount"] = str(tax_amount)
                            result["invoice_total"] = str(invoice_total)

                            valid_rows.append(result)

                        except (ValueError, InvalidOperation) as error:
                            errors.append(
                                f"Row {row_number}: {error}"
                            )

        except OSError as error:
            errors.append(f"Could not read input file: {error}")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(valid_rows)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        if errors:
            file.write("\n".join(errors))
        else:
            file.write("No validation errors found.\n")

    print(f"Valid invoices: {len(valid_rows)}")
    print(f"Validation errors: {len(errors)}")
    print(f"Output saved to: {OUTPUT_FILE}")
    print(f"Log saved to: {LOG_FILE}")


if __name__ == "__main__":
    main()
