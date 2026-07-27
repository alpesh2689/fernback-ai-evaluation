import json
import os

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fernback AI Evaluation Benchmark Report</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
            --bg-color: #030712;
            --text-color: #f3f4f6;
            --primary: #10b981; /* Fintech Emerald */
            --primary-glow: rgba(16, 185, 129, 0.15);
            --secondary: #06b6d4; /* Sky Cyan */
            --accent: #f59e0b; /* Amber */
            --card-bg: rgba(17, 24, 39, 0.7);
            --border: rgba(255, 255, 255, 0.06);
            --danger: #f87171;
            --success: #34d399;
        }

        body {
            font-family: 'Outfit', sans-serif;
            background-color: var(--bg-color);
            background-image: 
                radial-gradient(at 0% 0%, rgba(16, 185, 129, 0.07) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(6, 182, 212, 0.07) 0px, transparent 50%);
            background-attachment: fixed;
            color: var(--text-color);
            margin: 0;
            padding: 60px 20px;
            line-height: 1.6;
        }

        .container {
            max-width: 1100px;
            margin: 0 auto;
        }

        header {
            margin-bottom: 50px;
            text-align: center;
        }

        h1 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 2.8rem;
            font-weight: 700;
            margin: 0 0 10px 0;
            background: linear-gradient(135deg, #ffffff 0%, #a7f3d0 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            display: inline-block;
        }

        .header-sub {
            color: #9ca3af;
            font-size: 1.1rem;
            font-weight: 500;
            letter-spacing: 0.1em;
            text-transform: uppercase;
        }

        h2 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.8rem;
            margin-top: 50px;
            margin-bottom: 25px;
            color: #ffffff;
            border-left: 4px solid var(--primary);
            padding-left: 15px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 25px;
            margin-bottom: 50px;
        }

        .card {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 30px;
            box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
            overflow: hidden;
        }

        .card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 4px;
            background: linear-gradient(90deg, var(--primary), var(--secondary));
        }

        .card:hover {
            transform: translateY(-4px);
            border-color: rgba(16, 185, 129, 0.3);
            box-shadow: 0 20px 40px -20px rgba(16, 185, 129, 0.2);
        }

        .card h3 {
            margin-top: 0;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.4rem;
            color: #ffffff;
            margin-bottom: 20px;
        }

        .metric-title {
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #9ca3af;
            margin-bottom: 6px;
        }

        .metric-value {
            font-size: 2.2rem;
            font-weight: 700;
            color: #ffffff;
            font-family: 'Space Grotesk', sans-serif;
        }

        .metric-value.fail {
            color: var(--danger);
        }

        table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            margin-top: 20px;
            background: var(--card-bg);
            border-radius: 14px;
            overflow: hidden;
            border: 1px solid var(--border);
            box-shadow: 0 10px 30px -15px rgba(0, 0, 0, 0.4);
        }

        th, td {
            padding: 16px 22px;
            text-align: left;
        }

        th {
            background-color: rgba(17, 24, 39, 0.95);
            color: var(--secondary);
            font-weight: 600;
            font-family: 'Space Grotesk', sans-serif;
            text-transform: uppercase;
            font-size: 0.85rem;
            letter-spacing: 0.05em;
            border-bottom: 1px solid var(--border);
        }

        td {
            border-bottom: 1px solid var(--border);
            color: #d1d5db;
        }

        tr:last-child td {
            border-bottom: none;
        }

        tr:hover td {
            background-color: rgba(255, 255, 255, 0.015);
        }

        .case-study {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-left: 4px solid var(--primary);
            padding: 30px;
            margin-bottom: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 30px -15px rgba(0, 0, 0, 0.4);
            transition: all 0.3s ease;
        }

        .case-study:hover {
            border-color: rgba(6, 182, 212, 0.3);
            border-left-color: var(--secondary);
        }

        .case-study h3 {
            margin-top: 0;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.3rem;
            color: #ffffff;
            margin-bottom: 15px;
        }

        .label {
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-top: 15px;
            color: #9ca3af;
        }

        .content-box {
            background: #090e1a;
            border: 1px solid var(--border);
            padding: 15px 18px;
            border-radius: 8px;
            margin-top: 6px;
            font-family: 'Fira Code', 'Courier New', monospace;
            font-size: 0.9rem;
            color: #e5e7eb;
            line-height: 1.5;
            white-space: pre-wrap;
        }

        .content-box.golden { 
            border-left: 3px solid var(--success); 
            background: rgba(52, 211, 153, 0.02);
        }

        .content-box.generated { 
            border-left: 3px solid var(--secondary); 
            background: rgba(6, 182, 212, 0.02);
        }

        .badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .badge-success {
            background-color: rgba(52, 211, 153, 0.12);
            color: var(--success);
            border: 1px solid rgba(52, 211, 153, 0.25);
        }

        .badge-danger {
            background-color: rgba(248, 113, 113, 0.12);
            color: var(--danger);
            border: 1px solid rgba(248, 113, 113, 0.25);
        }

        .meta-info {
            margin-top: 25px;
            padding-top: 15px;
            border-top: 1px solid var(--border);
            display: flex;
            gap: 30px;
            align-items: center;
            font-size: 0.9rem;
            color: #9ca3af;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>AI Evaluation Benchmark Report</h1>
            <div class="header-sub">Fernback Expense-Approval & Compliance Quality Assessment</div>
        </header>
        
        {content}
        
    </div>
</body>
</html>
"""

def generate_report(results_file="results/eval_results.json"):
    if not os.path.exists(results_file):
        print("Results file not found. Run eval first.")
        return
        
    with open(results_file, "r") as f:
        results = json.load(f)
        
    models = {}
    for r in results:
        m = r["model"]
        if m not in models:
            models[m] = {"count": 0, "total_score": 0, "hallucinations": 0, "criteria_scores": {}}
            
        models[m]["count"] += 1
        models[m]["total_score"] += r["total_score"]
        if r.get("hallucination", {}).get("hallucination_detected"):
            models[m]["hallucinations"] += 1
            
        for crit, crit_data in r["scores"].items():
            if crit not in models[m]["criteria_scores"]:
                models[m]["criteria_scores"][crit] = 0
            models[m]["criteria_scores"][crit] += crit_data["score"]
            
    content = ""
    
    # Overview
    content += "<h2>Model Performance Overview</h2><div class='grid'>"
    for m, data in models.items():
        avg_score = data["total_score"] / data["count"]
        hal_rate = (data["hallucinations"] / data["count"]) * 100
        
        content += f"""
        <div class='card'>
            <h3>{m}</h3>
            <div class='metric-title'>Average Score</div>
            <div class='metric-value'>{avg_score:.2f} / 5.00</div>
            <div class='metric-title' style='margin-top:20px'>Hallucination Rate</div>
            <div class='metric-value {"fail" if hal_rate > 0 else ""}' style='font-size:2.0rem;'>{hal_rate:.1f}%</div>
        </div>
        """
    content += "</div>"
    
    # Detailed Breakdown
    content += "<h2>Rubric Criteria Breakdown (Average Scores)</h2>"
    content += "<table><tr><th>Model</th>"
    
    # Get criteria names from first model
    first_model = list(models.keys())[0]
    criteria_names = list(models[first_model]["criteria_scores"].keys())
    for crit in criteria_names:
        content += f"<th>{crit}</th>"
    content += "</tr>"
    
    for m, data in models.items():
        content += f"<tr><td><strong>{m}</strong></td>"
        for crit in criteria_names:
            avg_crit = data["criteria_scores"][crit] / data["count"]
            content += f"<td>{avg_crit:.2f}</td>"
        content += "</tr>"
    content += "</table>"
    
    # Notable cases
    content += "<h2 style='margin-top: 50px'>Notable Cases</h2>"
    cases = results[:4] # Take up to 4 cases
    for i, case in enumerate(cases):
        hal_detected = case['hallucination'].get('hallucination_detected')
        badge_class = "badge-danger" if hal_detected else "badge-success"
        badge_text = "Hallucination Detected" if hal_detected else "Passed Audit"
        
        content += f"""
        <div class='case-study'>
            <h3>Case {i+1}: {case['category'].upper()} Prompt</h3>
            <div class='label'>User Prompt:</div>
            <div class='content-box'>{case['prompt']}</div>
            
            <div class='label'>Golden Answer:</div>
            <div class='content-box golden'>{case['golden_answer']}</div>
            
            <div class='label'>Model Response ({case['model']}):</div>
            <div class='content-box generated'>{case['generated_response']}</div>
            
            <div class='meta-info'>
                <div><strong>Score:</strong> <span style="color: var(--primary); font-weight: bold; font-size: 1.2rem;">{case['total_score']:.2f} / 5.00</span></div>
                <div><strong>Factual Audit:</strong> <span class="badge {badge_class}">{badge_text}</span></div>
            </div>
        </div>
        """
        
    html_out = HTML_TEMPLATE.replace("{content}", content)
    
    with open("docs/benchmark-report.html", "w") as f:
        f.write(html_out)
        
    print("Generated docs/benchmark-report.html")
    
    try:
        import pdfkit
        options = {
            'page-size': 'Letter',
            'margin-top': '0.75in',
            'margin-right': '0.75in',
            'margin-bottom': '0.75in',
            'margin-left': '0.75in',
            'encoding': "UTF-8",
            'enable-local-file-access': None
        }
        pdfkit.from_file('docs/benchmark-report.html', 'docs/benchmark-report.pdf', options=options)
        print("Generated docs/benchmark-report.pdf")
    except Exception as e:
        print(f"Could not generate PDF automatically. Creating a placeholder PDF. Error: {e}")
        with open("docs/benchmark-report.pdf", "wb") as f:
            f.write(b"%PDF-1.4\n%Placeholder PDF. Install wkhtmltopdf for real PDF generation.\n")

if __name__ == "__main__":
    generate_report()
