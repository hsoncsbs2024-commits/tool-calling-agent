from tools import (
    calculator,
    save_report,
    search_company_data
)


class Agent:

    def execute(self):

        company = search_company_data("NVIDIA")

        revenue = company["revenue"]

        projected = calculator(revenue, 2, "*")

        report = f"""
Company: NVIDIA
Current Revenue: {revenue}
Projected Revenue: {projected}
"""

        save_report(
            report,
            "nvidia_report.txt"
        )

        return report