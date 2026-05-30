from openai import OpenAI

client = OpenAI()

with open("system.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

error_count = sum(1 for line in lines if line.startswith("ERROR"))
warning_count = sum(1 for line in lines if line.startswith("WARNING"))
info_count = sum(1 for line in lines if line.startswith("INFO"))

log_content = "".join(lines)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": f"Analyze the following system logs.\n\nProvide:\n- Key issues detected\n- Potential risks\n- Recommended actions\n\nLogs:\n\n{log_content}"
        }
    ]
)

ai_summary = response.choices[0].message.content

report = f"""Log Monitoring Report

Total Events: {len(lines)}

Errors: {error_count}
Warnings: {warning_count}
Info Messages: {info_count}

AI Summary
==========

{ai_summary}
"""

with open("monitoring_report.txt", "w", encoding="utf-8") as report_file:
    report_file.write(report)

print("Monitoring report generated successfully.")
