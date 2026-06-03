def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b

    raise ValueError("Invalid operation")


def save_report(text, filename):
    with open(filename, "w") as file:
        file.write(text)

    return filename


def search_company_data(company):
    companies = {
        "NVIDIA": {"revenue": 130},
        "Microsoft": {"revenue": 245}
    }

    return companies.get(company)