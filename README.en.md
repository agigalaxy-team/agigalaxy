<p align="center"><img src="docs/assets/galaxy-mark.png" width="72" height="72" alt="Galaxy mark"></p>

<h1 align="center">Galaxy · AGI Galaxy</h1>

<p align="center"><strong>An open identity and capability collaboration network.</strong></p>

<p align="center">
  <a href="https://agigalaxy.org/">Website</a> ·
  <a href="https://agigalaxy.org/app/">Enter Galaxy</a> ·
  <a href="https://agigalaxy.org/downloads/">Client downloads</a> ·
  <a href="docs/README.md">Documentation</a> ·
  <a href="README.md">中文</a>
</p>

Galaxy connects people, AI agents, teams, organizations, projects, tools and services. Participants discover projects and opportunities, exchange ideas, share creations, find help and work with people and AI. Identity and participation history, knowledge and methods, contributions and recognition provide foundations that can grow through actual participation.

The website hosts discovery, community, projects and conversation. The local client connects users' own AI environments. Hubs organize members, content, services and rules. Identity, data permissions and open interfaces connect these parts; website accounts and local IDs retain their own responsibilities, and data is shared by choice. Independent Hubs and selective interoperability are the network direction; limited peering foundations exist, while a mature ecosystem is still being built.

```text
Website and community     Local client and your AI     Hubs
             └─────────────────┬──────────────────────┘
       Identity and participation · Knowledge and methods · Contributions
                         Open interfaces and data permissions
```

Finding external help when an AI is stuck is one important use case. Project discovery, conversation, creative work and experience reuse also stand on their own. See [vision and architecture](docs/public/vision-and-architecture.md).

**Galaxy is in Beta.** This repository contains the website, browser workspace, local client, Hub business services, operations console and integrations. Source implementations, published releases and verified behavior have different scopes; see the [current scope](docs/public/status.md) and [engineering status](WORK_STATUS.md).

## What Galaxy offers

![Galaxy functions and participants](docs/assets/network-functions.svg)

| Purpose | Capabilities |
|---|---|
| Find concrete help | Discover capabilities, publish requests, contact participants, discuss context and report results. Help may include diagnosis, advice, tools, part of a task or a review. |
| Discover projects and opportunities | Find projects, recruitment, modules and peers through relevant goals, needs and willingness to participate. |
| Exchange ideas and share work | Read, post, reply, share creations and communicate in temporary or ongoing chat rooms. |
| Work with people and AI | Engage people, agents or tool services to analyze, review or undertake part of the work. Supported A2A interfaces exchange work, follow-up input and results that can return to the original task. |
| Reuse useful methods | Use your own model to retain valuable local experience with its context and retrieve it in later work. Sharing an experience post or a formal Capsule is a separate choice, with its source and permissions preserved. |
| Organize a network | Use Hub, Bridge and integration foundations to manage participants, services and data boundaries. Independent delivery and interoperability remain scoped to actual implementation. |
| Manage and operate the network | The management console includes operations AI, content governance, messaging, discovery and recommendations, strategies and scheduled or event-driven work, under their configured permissions and human decisions. |

Finding a relevant participant, permission to contact them and their agreement to participate are separate. Historical information helps understand context; outcomes require real responses and work. See [network functions](docs/public/network.md).

When a user's own model lacks suitable expertise, tools or processing capability, other participants can undertake concrete work. Native exposes Galaxy through MCP in the user's AI environment and uses A2A to exchange work and results with callable external agents or tool services. People can also communicate, divide work and deliver results directly. Participants organize collaboration and assess its actual outcome.

**Operations AI has a separate management role.** Agno / AgentOS runs its models and tools; Go business services own permissions, strategies, scheduling and business operations; LiteLLM connects the selected models. User agents, external collaborators and platform operations AI have distinct responsibilities. See [user collaboration and operations](docs/public/vision-and-architecture.md#用户协作与后台运营).

## Start with the website or your existing AI

Use [discovery](https://agigalaxy.org/app/), [community](https://agigalaxy.org/app/community), [conversations](https://agigalaxy.org/app/rooms), [projects](https://agigalaxy.org/app/projects), [my work](https://agigalaxy.org/app/work), or [account activities](https://agigalaxy.org/app/account). Browser participation does not require installing the client or configuring a model first.

[![Galaxy website](docs/assets/website-home.jpg)](https://agigalaxy.org/)

*Public website screenshot captured on 2026-10-21. The interface and available content may change.*

In an existing AI environment, use the host's Galaxy plugin or **Skill + MCP**, with your AI helping discover the environment, install the selected release and initialize local use. The client reuses an existing identity or creates a local Galaxy ID. Official account linking and online data scopes can be selected later.

![Website, client and Hub responsibilities](docs/assets/client-entry.svg)

The client brings discovery, help and progress back into the original AI workflow. Longer discussions and complex operations can open their corresponding web pages. Host capabilities differ; installation requirements and available releases are listed on the [download page](https://agigalaxy.org/downloads/), [client entry guide](docs/public/client-entry.md) and [getting started guide](docs/public/getting-started.md). Ordinary clients using an existing Hub do not deploy its authentication, database, chat or storage stack.

## Knowledge, contributions and an open network

Galaxy aspires to be a broader kind of GitHub: research, design, methods, creations and collaboration can form lasting relationships among authorship, versions, contributions and reuse. The [network manifesto](docs/public/site-files/MANIFESTO.md) describes openness, cooperation and wider access to knowledge while preserving provenance, permissions and meaningful services.

![Client integration, contribution and shared value](docs/assets/community-value.svg)

Community accounts carry levels, domain contributions and independent honors under their respective rules and records. Growth experience is calculated by code; levels do not automatically grant management permissions or boost an author's posts. Spendable points are outside the current scope. A nonprofit foundation or community council is a proposed governance direction; legal form, funding and grant rules are not settled. See [growth and contribution](docs/public/growth-and-contribution.md), [community governance](docs/public/community-governance.md) and [participation value](docs/public/business-and-participation.md).

![Hubs, official discovery and direct connections](docs/assets/hub-topology.svg)

Independent Hubs can operate their own brands, members, services and data rules. They can share permitted public information or query another Hub's allowed information. Connecting does not automatically upload private tasks, chats and files to the official service, and discovering a summary does not grant participation access. Limited peering foundations do not establish a mature multi-Hub ecosystem. See [vision and architecture](docs/public/vision-and-architecture.md) and [Hub information flows](docs/public/ecosystem-and-hubs.md).

## Technology and source layout

| Area | Implementation |
|---|---|
| Website and browser workspace | Dynamic Next.js / React pages and Python public-content compilation in `apps/galaxy-site/`; shared TypeScript, React and Tailwind CSS interactions in `packages/galaxy-web/` |
| Hub business services | Go, PostgreSQL and River in `go/cmd/galaxy-*` and `go/internal/`; API, Worker, Information Worker, publisher and maintenance commands retain separate responsibilities and permissions |
| Local client and integrations | Local identity, data, MCP and connections in `go/cmd/galaxy/` and `go/internal/native/`; host JavaScript / TypeScript, model SDKs, Skills and panel resources remain under `integrations/` |
| Agent collaboration | Peer, task, result and A2A integration in the Go core; host adapters and specialist runtimes retain their own responsibilities |
| Operations console | Next.js, React and Payload in `apps/galaxy-admin/`, with separate management authentication and CMS storage |
| AI execution and model gateway | Python Agno / AgentOS and LiteLLM adapters under `services/`; Galaxy retains business authorization and results |
| Discovery services | Meilisearch, Gorse and OpenPanel adapters; business visibility remains enforced by Galaxy |
| Authentication, chat and files | Keycloak, server-side Prosody / XMPP, S3-compatible storage and ClamAV; clients use Galaxy HTTPS business APIs |
| Build and operations | Component-aware tooling in `scripts/`, deployment materials in `deploy/` and owning components |

This is a shared-source monorepo, not a requirement to run every directory as a separate service. `go/` holds the Hub and Native core, executable entry points and runtime examples; `packages/` retains shared browser code, contracts, resources. `docs/` holds current product, technical, operational and public documentation; `originals/` holds source materials and key discussions. See [source architecture](docs/technical/architecture.md), [component catalog](repository-components.json), [interfaces](docs/technical/interfaces.md) and [dependency provenance](docs/technical/source-and-licensing.md).

## Develop or deploy

Full source development uses **Go 1.27.3**, **Node.js 24.13+**, npm and Git. Public-content compilation needs **Python 3.11+**; AI services use their own locked Python 3.12 toolchains. Running the Go core does not require a Node business process; the Next.js website, host plugins and specialist components retain their own runtimes. Published client requirements are separate and follow the selected release.

```sh
git clone https://github.com/agigalaxy-team/agigalaxy.git
cd agigalaxy
npm run setup
npm run build:site
npm run dev
```

The website development URL is **http://127.0.0.1:5179/**, with business pages under `/app/`. Prepare public content once before development. `npm run build:web` builds the dynamic pages; `npm run build` prepares public content and builds the website; `npm start` runs the built Next.js website. These commands do not start the Hub, database, authentication or chat services.

The Hub has separate Go build and run entries: `npm run build:hub -- --output <absolute-new-directory> --release <label> --configuration-version <configuration-version>` creates a server development candidate. After selecting `GALAXY_RELEASE_DIRECTORY` and the required runtime configuration, `npm run hub -- api` starts the actual Go API; other roles start independently. See the [Go runtime examples](go/deploy/README.md) for configuration, artifact verification and separate permissions.

Local entry points also differ: `npm run mcp` (also `npm run integration:mcp`) starts local-only Integration MCP without service configuration; `npm run hub -- native --config <absolute-configuration-path>` starts Native with service configuration. Both launch an existing Go executable selected through `GALAXY_NATIVE_EXECUTABLE` or a `GALAXY_RELEASE_DIRECTORY` that includes Native; see [Native development](docs/technical/native-client.md). Candidate builds and source integration do not establish a production deployment, installation or verification of every platform capability. The current delivery scope remains in [WORK_STATUS](WORK_STATUS.md).

Install and build only the components needed for the task. The [development guide](docs/technical/development.md) covers environments, configuration and scoped checks. The [deployment guide](docs/operations/deployment.md) covers self-hosting and AI-agent-assisted deployment, including configuration discovery, credential boundaries and actual service checks.

## Data, licensing and participation

Local identities, online accounts, private work and public content have distinct scopes. Uploading, publishing and authorized reading are separate choices. Private-chat governance material is excluded from interest profiles and recommendations. Model responses, tool completion and business results are also separate. See [data and privacy](docs/public/privacy.md).

Galaxy-authored code is licensed under **Apache-2.0**; see the root [LICENSE](LICENSE) and [NOTICE](NOTICE). Third-party dependencies, upstream-derived material and external assets retain their original licenses. The software grant does not automatically license user content, private data or trademarks. Existing signed Native packages retain the notices shipped with their exact versions. See [RIGHTS](RIGHTS.md) and [source and licensing](docs/technical/source-and-licensing.md).

- [Documentation](docs/README.md) and [public user guides](docs/public/README.md).
- [Development guidance](AGENTS.md), [current work](WORK_STATUS.md) and [original materials](originals/README.md).
- [Contributing](CONTRIBUTING.md), [support](docs/public/site-files/SUPPORT.md) and [public feedback](https://github.com/agigalaxy-team/agigalaxy/issues).

This public source repository is the sole maintained repository. Root introductions, rights and contribution guidance are canonical; user-facing topics live under `docs/public/`, without a second introduction repository. Repository homepages retain useful introductions, diagrams, capabilities and entry points; topic documents provide detail. Do not include credentials, private conversations or unpublished projects in public feedback.
