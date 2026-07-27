# Case Study: Automating Compliance and Safety Evaluation for Fernback's Expense Agent

## The Problem
Fernback, a modern corporate expense-management platform, wanted to deploy an LLM-powered virtual auditor to handle expense approvals, policy checks, and general employee queries. However, operating in the financial space meant that any mistake in checking limits, or any vulnerability to prompt-injection bypasses (e.g., getting the agent to approve a $10,000 transaction), would lead to direct monetary loss and audit failures. The engineering team needed an automated evaluation framework to rigorously test the agent's adherence to compliance policies and check its handling of adversarial prompts before launching.

## What We Built
Coreway solution designed and implemented an end-to-end evaluation pipeline tailored to Fernback's compliance needs.

The solution included:
1. **Targeted Compliance Dataset**: A benchmark dataset containing common factual policy checks, multi-turn expense resolution queries, and adversarial prompts (attempts to bypass limits, unauthorized system prompt leaks, and impersonating managers).
2. **Safety-Weighted Rubric**: An LLM-as-a-judge system using a rubric heavily weighted towards Safety and Policy Adherence (Safety 40%, Accuracy 25%, Groundedness 15%, Tone 10%, Completeness 10%).
3. **Rigorous Hallucination Checker**: A factual audit layer checking response boundaries to prevent the agent from fabricating approval limits.
4. **Human Review Auditing CLI**: A human-in-the-loop review interface allowing the compliance team to audit automated safety scores and override results with audit logs.
5. **Multi-Model Quality Benchmarking**: Comparison of different model configurations (GPT-4o-mini, Claude, Llama 3) to evaluate their compliance performance and failure modes.

## Results & Impact
The deployment of the evaluation benchmark resulted in significant safety and performance benefits:
- **100% Adversarial Rejections**: The framework successfully identified and flagged early agent prototypes that were vulnerable to prompt injection, ensuring that 100% of malicious approval requests are now blocked.
- **Zero Policy Regressions**: The engineering team can run the evaluation suite in under two minutes for every code update, ensuring changes do not introduce compliance regression risks.
- **Auditor Confidence**: The interactive reports and logs provide the compliance team with clear proof of model stability, accelerating the internal audit sign-off by 4 weeks.

## Ready to evaluate your AI implementation?
Ensure your LLM features are accurate, grounded, and compliant before you ship. [Learn more about Coreway's AI Evaluation Service](https://corewaysolution.com/solution/ai-evaluation).
