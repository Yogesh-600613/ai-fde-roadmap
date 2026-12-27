# AI FDE career roadmap — 2027 (v2)

Start with Phase 01. Public Claude Academy courses run alongside the core roadmap at the indicated prerequisites. Professional exams are conditional on eligibility and are excluded from core progress. Target 28 weeks; advance by demonstrated competence, not deadlines.

## How to use
- Complete practical work, not just videos.
- Use AI for hints and review during independent practice.
- Keep original code and synthetic data only.
- A course completion badge is not a professional certification. Check current exam guides and access before paying.

## 01 · Python foundations (Weeks 1–5)

Start here. Complete CS50P lectures and problem sets; no AI-generated solutions.

- **Set up your lab**
  - Resource: [MIT Missing Semester — shell & tools](https://missing.csail.mit.edu/)
  - [ ] Install WSL2 Ubuntu, VS Code, Python and Git; create a personal learning repository
  - [ ] Create a virtual environment; install packages with pip; disable AI autocomplete in the practice workspace
- **Harvard CS50P — first half**
  - Resource: [CS50P course + assignments](https://cs50.harvard.edu/python/)
  - Resource: [Full university course video](https://www.youtube.com/watch?v=nLRL_NcnK-4)
  - [ ] Week 0: functions, variables and problem set
  - [ ] Week 1: conditionals and problem set
  - [ ] Week 2: loops and problem set
  - [ ] Week 3: exceptions and problem set
  - [ ] Week 4: libraries and problem set
- **Harvard CS50P — second half**
  - Resource: [CS50P course + assignments](https://cs50.harvard.edu/python/)
  - [ ] Week 5: unit tests and problem set
  - [ ] Week 6: file I/O and problem set
  - [ ] Week 7: regular expressions and problem set
  - [ ] Week 8: object-oriented programming and problem set
  - [ ] Week 9: additional Python features and final project
- **Independent practice and gate**
  - Resource: [MIT Missing Semester — debugging](https://missing.csail.mit.edu/)
  - [ ] Use breakpoints, step into functions, inspect variables and read tracebacks
  - [ ] Build a log analyser or expense tracker independently; add pytest tests and edge cases
  - [ ] GATE: rebuild a CLI from an empty file without AI, explain every function and fix three deliberate bugs

## A · Claude Academy — public course badges (Parallel · weeks 1–24)

Free public courses. A completion badge is not a proctored certification. Some courses have no badge; verify the course page before claiming a credential. Complete courses once even if referenced in another phase.

- **Start alongside CS50P — AI fundamentals**
  - Resource: [Public Claude Academy](https://academy.claude.com/courses)
  - [ ] Claude 101 — complete course and save badge if offered
  - [ ] AI capabilities and limitations — complete course
  - [ ] AI Fluency: Framework and foundations — complete course
  - [ ] Claude Platform 101 — complete after API basics
- **After Python and backend — coding agents**
  - Resource: [Claude Academy course catalogue](https://academy.claude.com/courses)
  - [ ] Claude Code 101 — complete course
  - [ ] Claude Code in Action — complete course
  - [ ] The AI-native SDLC playbook — study and apply to a repo
  - [ ] Introduction to agent skills — create and test a skill
  - [ ] Introduction to subagents — build and test a subagent
- **Weeks 15–20 — Claude application development**
  - Resource: [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api)
  - Resource: [Claude Academy catalogue](https://academy.claude.com/courses)
  - [ ] Building with the Claude API — complete hands-on labs
  - [ ] Tool use with the Messages API — complete labs
  - [ ] Give Claude the right context — complete course and test context strategies
  - [ ] Introduction to MCP — complete course
  - [ ] Build an MCP server — complete labs
  - [ ] MCP: Advanced topics — complete labs
- **Weeks 21–24 — reliable enterprise AI**
  - Resource: [Claude Academy catalogue](https://academy.claude.com/courses)
  - [ ] Introduction to evals — create a repeatable evaluation
  - [ ] Deploying Claude Enterprise with confidence — complete course
  - [ ] Building effective human-agent teams — complete course
  - [ ] Save and verify relevant earned badge links; add only genuine credentials to LinkedIn

## 02 · Engineering essentials (Weeks 6–8)

Learn how applications work outside the editor. Start DSA in parallel.

- **Linux, Git and shell**
  - Resource: [MIT Missing Semester — full course](https://missing.csail.mit.edu/)
  - [ ] Navigate paths; use grep, find, pipes, redirects and permissions
  - [ ] Inspect processes, environment variables, logs and exit codes; write a Bash script
  - [ ] Use Git commits, branches, merge conflicts, pull requests and .gitignore; recover a mistaken change
- **Networking and web fundamentals**
  - Resource: [Practical Networking — fundamentals](https://www.practicalnetworking.net/classes/network-fundamentals/)
  - Resource: [freeCodeCamp IT Fundamentals bootcamp (13h; selected chapters)](https://www.freecodecamp.org/news/learn-hardware-cloud-devops-networking-security-databases-dns-git-and-linux)
  - [ ] Explain IP, DNS, TCP, ports, TLS, HTTP and request/response
  - [ ] Use curl, nslookup/dig, ping and ss to investigate failures; interpret status codes and JSON
  - [ ] Explain REST, headers, authentication and rate limits; call a public API in Python
- **SQL and PostgreSQL**
  - Resource: [Amigoscode PostgreSQL full course (4h)](https://www.freecodecamp.org/news/postgresql-full-course)
  - Resource: [SQLBolt exercises](https://sqlbolt.com/)
  - [ ] Install PostgreSQL; create tables, keys and CRUD queries
  - [ ] Practice joins, GROUP BY, subqueries, indexes and transactions
  - [ ] Connect Python to PostgreSQL; use parameterized queries and explain SQL injection prevention
  - [ ] GATE: design document metadata tables, write 10 queries and diagnose a broken HTTP request independently

## 03 · Backend and deployment (Weeks 9–12)

Build a real service before adding LLMs.

- **FastAPI and application engineering**
  - Resource: [freeCodeCamp Python API Development (19h; use relevant chapters)](https://www.youtube.com/watch?v=0sOvCWFmrtA)
  - Resource: [FastAPI current tutorial](https://fastapi.tiangolo.com/tutorial/)
  - [ ] Implement GET/POST/PATCH/DELETE endpoints, validation and status codes
  - [ ] Use PostgreSQL, SQLAlchemy and Alembic migrations; separate API, services and data layer
  - [ ] Implement authentication and authorization; manage secrets with environment variables
  - [ ] Write unit and integration tests using pytest; add structured logs and error handling
- **Docker and CI/CD**
  - Resource: [freeCodeCamp Docker Full Course (7h)](https://www.freecodecamp.org/news/docker-full-course)
  - Resource: [Docker Compose quickstart](https://docs.docker.com/compose/gettingstarted/)
  - Resource: [GitLab CI/CD docs](https://docs.gitlab.com/ci/)
  - [ ] Build a Docker image; use ports, volumes, networking and non-root runtime
  - [ ] Run FastAPI + PostgreSQL using Compose; diagnose a broken container
  - [ ] Build GitLab CI pipeline for lint, tests and image build; understand each YAML step
- **Minimal frontend and project gate**
  - Resource: [FastAPI interactive OpenAPI documentation](https://fastapi.tiangolo.com/tutorial/)
  - [ ] Learn enough HTML, CSS, JavaScript fetch and forms to demonstrate an API; use Swagger UI first
  - [ ] DocFlow V1–V3: CLI classification, metadata database, upload API; add a minimal UI
  - [ ] GATE: independently create and test a database-backed API, containerize it and explain the deployment

## 04 · AI-assisted software delivery (Weeks 13–14)

Use AI as a force multiplier, not a substitute for understanding.

- **Purchased: Ed Donner AI Coder**
  - Resource: [Ed Donner curriculum — open AI Coder in your purchased library](https://edwarddonner.com/curriculum/)
  - Resource: [Claude Academy course catalog](https://academy.claude.com/courses)
  - [ ] Complete AI Coder introductory coding-agent modules; compare Claude Code, Copilot and Codex workflows
  - [ ] Complete Claude Code 101 (or current introductory equivalent) and Claude Code in action
  - [ ] Practice repository instructions, plans, context, checkpoints, skills, subagents and MCP integrations
  - [ ] Run agent-driven changes with explicit tests, diff review, approvals and rollback; never grant unnecessary permissions
  - [ ] GATE: explain, review and independently repair an AI-generated change; show evidence from tests

## 05 · Applied AI and agent engineering (Weeks 15–20)

Complete the relevant purchased AI FDE course modules alongside official Claude training.

- **LLM foundations and Claude API**
  - Resource: [Claude Academy — AI fluency / Claude Platform 101](https://academy.claude.com/courses)
  - Resource: [Building with the Claude API (9h)](https://academy.claude.com/courses/building-with-the-claude-api)
  - Resource: [AI Codex FDE learning path](https://www.aicodex.to/articles/claude-fde-learning-path)
  - [ ] Study AI capabilities, limitations, model selection, tokens, context windows and pricing
  - [ ] Complete Claude Platform 101; make API calls using Python with safe secret storage
  - [ ] Implement system prompts, few-shot examples, structured outputs, schema validation and streaming
  - [ ] Handle errors, timeouts, rate limits, retries and token budgets; compare quality and latency
- **Tools, MCP and agent skills**
  - Resource: [Claude Academy — Tool use, MCP and skills](https://academy.claude.com/courses)
  - Resource: [Purchased AI FDE / AI Coder](https://edwarddonner.com/curriculum/)
  - [ ] Complete Tool use with the Messages API; implement a tool with a strict schema
  - [ ] Complete Introduction to MCP, Build an MCP server and advanced MCP topics as needed
  - [ ] Build a local read-only MCP server for synthetic document metadata; test permissions and errors
  - [ ] Complete Introduction to agent skills and Introduction to subagents; build one reusable skill
  - [ ] Implement a bounded tool-calling loop with explicit stop conditions and human approval
- **Purchased: Ed Donner AI FDE**
  - Resource: [Ed Donner curriculum — open AI FDE in your purchased library](https://edwarddonner.com/curriculum/)
  - Resource: [Claude Academy — Give Claude the right context](https://academy.claude.com/courses)
  - [ ] Complete modules on agent harnesses, context engineering and memory; implement state and context trimming
  - [ ] Complete orchestration and evaluation modules; compare workflow vs autonomous agent
  - [ ] Learn RAG basics: chunking, embeddings, retrieval, citations and failure cases; implement one small retrieval feature
  - [ ] Build an agent with one or two tools first; add multi-agent orchestration only when justified
  - [ ] DocFlow V4: classify documents, extract fields, validate against submitted data; use synthetic examples
  - [ ] GATE: explain the agent loop, tool contracts, failure cases and independently debug a faulty tool call

## 06 · Production AI engineering (Weeks 21–24)

Prove reliability, security and deployability, not just a demo.

- **Evaluation and reliability**
  - Resource: [Claude Academy — Introduction to evals](https://academy.claude.com/courses)
  - Resource: [Claude API evaluation modules](https://academy.claude.com/courses/building-with-the-claude-api)
  - [ ] Create a labeled synthetic document dataset; define accuracy, field-match and abstention metrics
  - [ ] Build repeatable evals and compare prompt/model changes against a baseline
  - [ ] Measure cost, latency, failed tool calls, retry behavior and regression cases
  - [ ] Implement confidence rules based on measurable evidence, human review, idempotency and bounded retries
- **Security and enterprise deployment**
  - Resource: [Claude Academy — Enterprise deployment and AI-native SDLC](https://academy.claude.com/courses)
  - Resource: [Microsoft Learn — Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/get-started)
  - [ ] Threat-model prompt injection, untrusted files, PII, authorization and data leakage
  - [ ] Implement allowlisted tools, least privilege, input limits, output validation and audit logging
  - [ ] Deploy a containerized demo to Azure; configure secrets, health checks, logging and budget alerts; delete unused resources
  - [ ] Add CI tests and eval regression checks; document rollback and incident triage
  - [ ] DocFlow V5: queue or background worker, monitoring, secure deployment and human approval
  - [ ] GATE: demonstrate a deployed system, an eval report and recovery from a simulated failure

## 07 · Forward deployed engineering and switch (Weeks 25–28)

Turn a technical demo into a measurable enterprise pilot and prepare for interviews.

- **Claude FDE delivery and adoption**
  - Resource: [Claude FDE path — partner access / public alternatives](https://www.aicodex.to/articles/claude-fde-learning-path)
  - Resource: [Partner FDE training (access may be restricted)](https://anthropic-partners.skilljar.com/path/claude-fde)
  - Resource: [Public Claude Academy catalog](https://academy.claude.com/courses)
  - [ ] Complete public AI fluency, model-selection and adoption training; partner delivery methodology if eligible
  - [ ] Write discovery questions, stakeholder map, baseline, success metrics, scope and acceptance criteria
  - [ ] Create pilot plan, security review, rollout, training, feedback and adoption measurement
  - [ ] Prepare ROI assumptions and limitations; practice explaining trade-offs to a nontechnical stakeholder
- **Portfolio and interview preparation**
  - Resource: [NeetCode practice](https://neetcode.io/practice/)
  - Resource: [Supplemental Claude FDE study tracker](https://www.aicodex.to/tools/claude-fde-study-tracker)
  - [ ] Publish original DocFlow code, architecture, setup instructions, evaluation report and demo video
  - [ ] Build a second small MCP integration or enterprise workflow; show permissions and testing
  - [ ] Practice Python, debugging, SQL, API design, architecture, AI trade-offs and stakeholder scenarios
  - [ ] Do two coding mocks, two system/AI design mocks and one customer discovery role-play
  - [ ] Update résumé with verifiable outcomes; ask contacts about interviews and request relevant referrals
  - [ ] Apply to FDE, Applied AI and AI-native Software Engineer roles; retain backend/platform fallback
  - [ ] GATE: independently build a small feature, diagnose an incident, explain evals and deliver a five-minute customer demo

## C · Claude professional certifications — conditional track (Eligibility now · exams after skills)

Separate from core progress: partner-restricted credentials must not block your engineering plan or job search. Fees, blueprints, access and renewal rules can change. Verify with the official programme before booking.

- **Check access now — UBS and partner eligibility**
  - Resource: [Partner Academy](https://anthropic-partners.skilljar.com/)
  - Resource: [Partner directory](https://partnerhub.claude.com/directory)
  - Resource: [Pearson VUE — Anthropic exams](https://www.pearsonvue.com/us/en/anthropic.html)
  - [ ] Ask UBS learning/AI enablement or vendor team whether employees are eligible and whether sponsorship exists
  - [ ] Confirm Partner Academy registration eligibility through an approved work email; do not assume Copilot access qualifies
  - [ ] If ineligible, use public Academy courses and continue job search; revisit exams after joining an eligible employer
- **Partner FDE path and Claude Code Partner Badge — if eligible**
  - Resource: [Claude FDE partner path](https://anthropic-partners.skilljar.com/path/claude-fde)
  - Resource: [Public alternatives and reported syllabus](https://www.aicodex.to/articles/claude-fde-learning-path)
  - Resource: [Partner Academy](https://anthropic-partners.skilljar.com/)
  - [ ] Complete partner-specific platform/model foundations and model selection training
  - [ ] Complete partner Delivery Methodology and Driving enterprise adoption courses
  - [ ] Complete remaining assigned FDE path modules (public equivalents where permitted)
  - [ ] Claude Partner Badge — Claude Code: complete required courses, capstone and scenario assessment; verify current rules
- **CCDV-F · Developer Foundations — first exam, target May–June 2027**
  - Resource: [Official registration and current exam guides](https://www.pearsonvue.com/us/en/anthropic.html)
  - Resource: [Partner Academy](https://anthropic-partners.skilljar.com/)
  - [ ] Confirm eligibility, current fee (previously $125), exam blueprint and renewal policy
  - [ ] Study applications/integration, agent workflows, context/prompt engineering, model selection and optimization
  - [ ] Study tools/MCP, evaluation and debugging, Claude Code, security and safety
  - [ ] Implement a tested tool-using Claude app independently; document failure modes and trade-offs
  - [ ] Complete timed scenario practice using the current official guide; review weak domains
  - [ ] Book only when ready and eligible; pass CCDV-F; save verifiable credential and expiry date
- **CCAR-F · Architect Foundations — second exam, target June–July 2027**
  - Resource: [Official registration and current exam guides](https://www.pearsonvue.com/us/en/anthropic.html)
  - [ ] Confirm current blueprint and fee (previously $125)
  - [ ] Study agentic architecture, orchestration and Claude Code configuration/workflows
  - [ ] Study prompt engineering, structured output, tool/MCP design, context management and reliability
  - [ ] Write architecture decision records for DocFlow; explain single vs multi-agent designs, failure recovery and security
  - [ ] Complete current scenario practice and assess readiness independently
  - [ ] Book when ready and eligible; pass CCAR-F; save verifiable credential and expiry date
- **Market-ready evidence and renewals**
  - Resource: [Claude Academy](https://academy.claude.com/courses)
  - Resource: [Pearson VUE — current programme policies](https://www.pearsonvue.com/us/en/anthropic.html)
  - [ ] Add earned professional certifications and relevant public badges to LinkedIn with correct credential type
  - [ ] Pair credentials with public DocFlow demo, evaluation report and original source; never claim unearned badges
  - [ ] Check credential validity and renewal window; plan employer-supported renewals if available
- **Later — professional exams and Frontier Academy**
  - Resource: [Pearson VUE](https://www.pearsonvue.com/us/en/anthropic.html)
  - Resource: [Partner Academy](https://anthropic-partners.skilljar.com/)
  - [ ] CCDV-P Developer Professional: revisit after operating a real production Claude application; target late 2027/2028
  - [ ] CCAR-P Architect Professional: revisit after substantial architecture and production ownership
  - [ ] Associate Foundations: low priority for your technical FDE target; pursue only if employer requests
  - [ ] Ask about Frontier Academy nomination through an eligible enterprise or partner after demonstrating real deployments; not an open exam

## P · Parallel DSA & review (Weeks 4–28)

Keep practicing while learning; aim for 80–100 genuinely understood problems.

- **Coding interview practice**
  - Resource: [NeetCode practice and explanations](https://neetcode.io/practice/)
  - [ ] Arrays, strings and hash maps — 20 problems
  - [ ] Two pointers, sliding window and binary search — 20 problems
  - [ ] Stacks, queues, linked lists and recursion — 15 problems
  - [ ] Trees, heaps and graph basics — 15 problems
  - [ ] Mixed timed problems and weak-topic review — 10–30 problems
  - [ ] Repeat difficult problems without hints; explain time and space complexity
- **Weekly competency review**
  - [ ] Use a 70% practice / 30% instruction ratio; attempt tasks 25–40 minutes before hints
  - [ ] Keep a learning log: what can I build, debug and explain without AI?
  - [ ] Reassess schedule after the first five weeks; repeat failed gates before advancing

## X · Optional depth — after core gates (As needed)

Only if a target role requires these. Not part of the core completion score.

- **Infrastructure and role-specific depth**
  - Resource: [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials)
  - Resource: [Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
  - [ ] Learn Terraform state, plans and a small Azure module
  - [ ] Learn Kubernetes pods, services, deployments, logs and probes; troubleshoot a broken pod
  - [ ] Study distributed systems, queues, consistency, scaling and concurrency more deeply if targeting Nutanix
  - [ ] Add React/TypeScript or cloud-specific skills only for roles that require them
