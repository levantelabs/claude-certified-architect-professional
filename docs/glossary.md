# Glossary

The words this kit and the exam use, in plain English. Skim it once, then come back when a question uses a word you don't know.

## Designing a solution

| Term | What it means |
|---|---|
| **Binding constraint** | The one condition that decides, because it can't be negotiated: a contract, a law, a hard limit. It rules out options that would otherwise be better. |
| **Trade-off** | What you give up by choosing one option over another. |
| **ADR** (architecture decision record) | A short document: what was decided, why, and which options were rejected. |
| **Workflow** | Steps fixed in advance, some of them done by the model. |
| **Agent** | A model that decides its own next step, uses tools and continues until the task is done. |
| **Subagent** | An agent that another agent starts for one part of the job, with its own separate context. |
| **Surface** | Where you buy and call Claude: Anthropic's API, Amazon Bedrock, Google Cloud, Microsoft Foundry. Features and data rules differ. |
| **Runtime** | The program that runs the agent's loop: your own code, the Agent SDK or Managed Agents. |
| **Human in the loop** | A person approves before something happens. Worth it for actions you can't undo. |

## Talking to the model

| Term | What it means |
|---|---|
| **Token** | A piece of text, often part of a word. Models read, write and charge by the token. |
| **Context window** | Everything the model can see at once: instructions, documents, conversation. |
| **System prompt** | The standing instructions given before the conversation starts. |
| **Few-shot** | Showing the model a few solved examples inside the prompt. |
| **Structured output** | An answer in a fixed format, such as JSON, that a program can read. |
| **Effort** | The setting for how much the model thinks before it answers. More effort costs more time and money. |
| **Prompt caching** | Reusing the unchanged start of a prompt so you don't pay full price for it again. It breaks if anything near the start changes. |
| **Model tiers** | Opus is the most capable of the three this kit compares, Sonnet sits in the middle, Haiku is the fastest and cheapest. |
| **Batch** | Sending many requests to be processed later at a lower price. For work nobody is waiting for. |

## Connecting it to other systems

| Term | What it means |
|---|---|
| **Tool call** | The model asks your program to run something, such as "look up order 123". Your program runs it and returns the result. |
| **MCP** (Model Context Protocol) | An open standard for connecting models to tools and data. An **MCP server** offers the tools. |
| **RAG** (retrieval-augmented generation) | Search your documents first, then have the model answer from what was found. |
| **Skill** | A folder of instructions Claude loads only when a task needs it. |
| **Idempotency** | Doing it twice has the same effect as doing it once. It stops a retry from paying an invoice twice. |
| **Backoff** | Waiting longer after each failed attempt before trying again. |
| **p95 latency** | 95 of every 100 requests are faster than this. |

## Checking that it works

| Term | What it means |
|---|---|
| **Eval** | A test for an AI system: a set of cases with a way to score the answers. |
| **Baseline** | The score before you change anything. Without it you can't say a change helped. |
| **Regression** | Something that worked and no longer does after a change. |
| **LLM judge** | A model that scores another model's answers. It must be compared with human scores first. |
| **κ (kappa)** | How much two graders agree, beyond what luck would give. |
| **Confidence interval** | The range where the true value probably is. With few cases the range is wide, and a "2-point improvement" may be nothing. |

## Keeping it safe

| Term | What it means |
|---|---|
| **Least privilege** | Give each agent only the tools and data its job needs. |
| **Deterministic control** | A rule enforced by code, which always applies. An instruction in a prompt is not one. |
| **Prompt injection** | Text inside a document or web page that tries to give the model orders. |
| **PII / PHI** | Personal data / health data. |
| **Data residency** | The rule about which country or region data must stay in. |
| **ZDR** (zero data retention) | An agreement under which the provider doesn't store your requests after answering. |
| **BAA** | The contract US health law (HIPAA) requires before a supplier handles health data. |

## Words from this kit

| Term | What it means |
|---|---|
| **D1 to D7** | The seven topics (*domains*) of the exam. **D3.8** is objective 8 of domain 3. |
| **Trap** | The kind of reasoning mistake behind a wrong option, such as trusting the model where you need a control. |
| **Sprint** | A 25-minute session that mixes flashcards and questions from several domains. |
| **Leitner / spaced repetition** | What you get right comes back later and later. What you miss comes back soon. |
| **Feynman** | Explaining an idea out loud in simple words. Where you get stuck is what you don't know yet. |
| **Calibration** | Whether you are right when you feel sure. |
| **Mock** | A practice exam with a clock and no feedback until the end. |
| **Claude Academy** | Anthropic's free public courses. |
| **Partner Academy** | Anthropic's training site for companies in its partner network. You register for the exam there. |
| **Foundations** | *Claude Certified Architect – Foundations*, the earlier exam. Its content is assumed knowledge here. |
