def search_company_data(company):
    companies = {
        "NVIDIA": {"revenue": 130},
        "Microsoft": {"revenue": 245},
        "Google": {"revenue": 307},
        "Amazon": {"revenue": 575},
        "Apple": {"revenue": 391}
    }

    return companies.get(company)