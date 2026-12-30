# MCP Servers for Cloud FinOps and Cost Optimization

**Last Updated**: December 2026

A curated registry of 26 MCP servers for cloud cost optimization, FinOps automation, and AI-powered cost management across AWS, Azure, and GCP. Includes cloud provider billing servers, tagging governance tools, and workflow integrations (JIRA, Slack).

See [`configs/registry.yaml`](./configs/registry.yaml) for the machine-readable registry.

---

## Which MCP servers are available for FinOps?

### AWS Cloud Cost Servers
- **[AWS MCP Servers](./aws.md)** — Remote server (15,000+ APIs), Pricing API, Cost Explorer, CloudWatch, Billing & Cost Management, CFM Tips

### Azure Cloud Cost Servers
- **[Azure MCP Servers](./azure.md)** — 🆕 Official ARM / Azure FinOps MCP Server (public preview), @azure/mcp with retail pricing, community FinOps server for billing data

### GCP Cloud Cost Servers
- **[GCP MCP Servers](./gcp.md)** — BigQuery billing exports, Compute Engine, GKE, community servers

### Multi-cloud Cost Servers
- **[Costory FinOps MCP](https://docs.costory.io/features/mcp)** — Hosted FinOps agent MCP: one allocated view of cloud, AI and data costs across providers (AWS, GCP, Azure, LLM APIs, data clouds), shared by your whole team with SSO; allocation from telemetry (Kubernetes, Datadog, dbt), cost-change explanations, alerts and reports from chat. Starter $300/mo, 30-day free trial
- **[DataExit Kit (`NGrey9/dataexit-eu-act`)](https://github.com/NGrey9/dataexit-eu-act)** — Local-first, MIT-licensed EU Data Act Article 29 cloud-egress and switching-fee compliance server (zero dependencies, `BigInt` cent-exact `EUR`/`USD` math, 7-control Chapter VI scoring, and Art. 25/29 fee-waiver notices across AWS, Azure, GCP, and SaaS). Runs locally via `node src/mcp-server.ts` with no cloud credentials; optional commercial documentation packs.
- **[nable (finops-mcp)](https://github.com/getnable/finopsmcp)** — Local-first, open-source server for AWS, Azure, GCP and Kubernetes plus AI and SaaS spend: cost queries, anomaly detection, rightsizing, LLM token tracking by model, and propose-only remediation that opens a pull request to fix waste. Nothing leaves the machine.

### AI Cost & FinOps Knowledge Servers
OptimNow, the maintainer of this repository, builds the first three servers. All five are read-only and require no credentials. The first four offer hosted endpoints.
- **[Cloud FinOps MCP](https://github.com/OptimNow/cloud-finops-skills)** — FinOps knowledge for AI agents: curated references on AWS, Azure, GCP and OCI billing mechanics, commitments, allocation, AI inference economics and data platforms, plus named-pattern waste-detection playbooks with tested queries. Hosted endpoint or `pip install cloud-finops-mcp`
- **[OptimToken MCP (AI Pricing Hub)](https://github.com/OptimNow/ai-pricing-hub-mcp)** — Live, dated LLM prices for 250+ models and compute instance rates across seven clouds: model comparison and recommendation, cost per request and per month from your token shape, cache hit rate and batch eligibility
- **[AI ROI Calculator MCP](https://github.com/OptimNow/ai-roi-calculator-mcp)** — Business case for an LLM use case: ROI, payback, break-even volume and sensitivity analysis from live prices and a 3-layer cost model (inference, harness, business value)
- **[PromptSpend MCP](https://github.com/AndrewAvery7/promptspend)** — LLM API list prices with the vendor page and last-confirmed date on every price: price lookup (optionally as of a past date), monthly cost of a described workload on each model, and cheaper-model candidates. Hosted at `https://promptspend.dev/mcp` or `npx -y @promptspend/mcp`
- **[Reduce AI Costs](https://github.com/cheaper-inference/reduce-ai-costs/blob/main/docs/distribution.md#local-mcp-server)** — Local stdio server that finds OpenAI and Anthropic calls in code and compares token usage with Cheaper Inference rates. To try it offline, set both absolute paths in the [example config](./configs/reduce-ai-costs.json) and call `analyze_ai_costs` with `{}`. Replace `--scan-only` with `--usage FILE --catalog FILE` to price a local export offline.

### Workflow & Collaboration
- **[FinOps Tagging Compliance](./tagging.md)** — Tag compliance checking, drift detection, cost attribution gap analysis
- **[JIRA for FinOps](./jira.md)** — Cost anomaly ticketing, optimization tracking, remediation workflows
- **[Slack for FinOps](./slack.md)** — Cost alerts, budget notifications, cross-team collaboration

---

## Where can I find more MCP servers?

- **Official MCP Registry**: [modelcontextprotocol.io/registry](https://modelcontextprotocol.io/registry)
- **MCPdb**: [mcpdb.org](https://mcpdb.org) — 10,000+ servers
- **Awesome MCP Servers**: [github.com/punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)

---

← [Back to Home](../README.md)
