from tools import (
    calculator,
    save_report,
    search_company_data
)

class Agent:

    def execute(self, company_name):

        company = search_company_data(company_name)

        if not company:
            return "Company not found"

        revenue = company["revenue"]

        projected = calculator(revenue, 2, "*")

        report = f"""
Company: {company_name}
Current Revenue: {revenue}
Projected Revenue: {projected}
"""

        save_report(report, f"{company_name}_report.txt")

        return report