# SOMA AI SAEF MCP Server: Carbon, Energy and Water of AI Calls

**Last Updated**: December 2026

Estimates the carbon (kg CO2e), electricity and water of AI model calls, by model class and cloud region, using the SOMA AI Emission Factors (SAEF) dataset. It returns **estimates, not measurements**, and **no prices or costs**, so pair it with a cost server such as [OptimToken MCP](https://github.com/OptimNow/ai-pricing-hub-mcp) when a FinOps question needs both.

> **Disclosure**: this page was submitted by SOMA AI, the publisher of the server and the dataset.

← [Back to Servers](./INDEX.md) | [Home](../README.md)

---

## At a glance

| | |
|---|---|
| **Publisher** | SOMA AI (somaai.earth) |
| **Hosted endpoint** | `https://mcp.somaai.earth/mcp` (streamable HTTP) |
| **Local server** | `uvx --from "saef[mcp]" saef-mcp` (stdio) |
| **Code and docs** | [guillermollopis/soma-ai-emission-factors](https://github.com/guillermollopis/soma-ai-emission-factors), [somaai.earth/ai-footprint/developers](https://somaai.earth/ai-footprint/developers) |
| **Credentials** | None for non-commercial use. No login |
| **Licence** | Data: SOMA AI Emission Factors Data Licence 1.0 (Non-Commercial). Code: PolyForm Noncommercial 1.0.0 |

## Tools

All six tools are read-only.

- `estimate_footprint` — carbon (central and high case), facility energy and water for a token count, model and region
- `estimate_chat_usage` — the same, counted in chat messages (1,210 tokens per exchange: 928 input, 282 output)
- `estimate_modality` — the same for embeddings, reranking, moderation, image generation, transcription, text-to-speech, realtime voice and video generation (video values are indicative)
- `model_class` — the SAEF class (A small, B mid-size, C large) for a model identifier
- `list_regions` — the region codes the other tools accept (AWS, Azure and Google Cloud regions, countries, `eu-27`, `global`)
- `compare_regions` — carbon and water for the same workload across regions, lowest carbon first

The server also exposes the resource `saef://about` with the licence, dataset DOI and method paper.

## Licence and access: read before using at work

The free, keyless route is for **non-commercial use only**: personal use, academic and non-profit research, journalism, charities and government. Any use by a company or freelancer, including internal ESG/CSRD reporting, needs a commercial licence ([somaai.earth/licensing](https://somaai.earth/licensing)). Without a key the hosted endpoint allows 60 tool calls per hour per IP address; a commercial key is sent as `Authorization: Bearer <key>`.

## Tested

Tested on 18 December 2026 with `curl` against the hosted endpoint from Linux (no MCP client): `initialize` returned the server name `saef` and version 3.15.0, `tools/list` returned the six tools above, and `estimate_chat_usage` (100 messages, `gpt-4o`, `eu-west-1`) returned a carbon estimate of about 3.2 g CO2e (central case) from dataset v3.8.3. The local stdio server (`saef` 3.15.0, installed with `pip install "saef[mcp]"`) returned the same `model_class` answer for `gpt-4o` (class B).

```bash
curl -s -X POST https://mcp.somaai.earth/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

---

← [Back to Servers](./INDEX.md)
