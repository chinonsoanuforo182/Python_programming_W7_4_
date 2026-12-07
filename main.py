from dataclasses import dataclass

DELIMITER = ";"


@dataclass
class Timestamp:
    weekday: str
    hour: str
    consumption: float
    price: float


def read_file(filename):
    timestamps = []

    with open(filename, "r") as file:
        for line in file:
            if line.strip() == "":
                continue

            row = line.rstrip()
            columns = row.split(DELIMITER)

            timestamp = Timestamp(
                columns[0],
                columns[1],
                float(columns[2]),
                float(columns[3])
            )

            timestamps.append(timestamp)

    return timestamps


def print_usage(timestamps):
    print("Electricity usage:")

    for timestamp in timestamps:
        total = timestamp.consumption * timestamp.price

        print(
            f" - {timestamp.weekday} {timestamp.hour}:00, "
            f"price {timestamp.price:.2f}, "
            f"consumption {timestamp.consumption:.2f} kWh, "
            f"total {total:.2f} €"
        )


def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    print(f'Reading file "{filename}".')

    timestamps = read_file(filename)

    print_usage(timestamps)

    print("Program ending.")


main()