<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/hero-r4.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/hero-r4.svg" />
  <img src="./assets/blueprint/dark/hero-r4.svg" width="100%" alt="Engineering Systems — Gustavo Morais: Software, Automation, AI &amp; Systems Integration" />
</picture>

<br/>

<p align="center">
  <a href="https://the-cube-portfolio.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/btn-portfolio.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/btn-portfolio.svg" />
      <img src="./assets/blueprint/dark/btn-portfolio.svg" width="32%" alt="Portfólio 3D — The Cube" />
    </picture>
  </a>
  <a href="https://www.linkedin.com/in/gustavo-morais-372620321">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/btn-linkedin.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/btn-linkedin.svg" />
      <img src="./assets/blueprint/dark/btn-linkedin.svg" width="32%" alt="LinkedIn — Gustavo Morais" />
    </picture>
  </a>
  <a href="mailto:gmorais.net@outlook.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/btn-email.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/btn-email.svg" />
      <img src="./assets/blueprint/dark/btn-email.svg" width="32%" alt="Enviar email para gmorais.net@outlook.com" />
    </picture>
  </a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/divider-r4.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/divider-r4.svg" />
  <img src="./assets/blueprint/dark/divider-r4.svg" width="100%" alt="" />
</picture>

</div>

### `01 // ARCHITECTURE STACK`

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/stack-r4.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/stack-r4.svg" />
    <img src="./assets/blueprint/dark/stack-r4.svg" width="100%" alt="Architecture Stack — 6 domínios tecnológicos conectados por barramento central" />
  </picture>
</div>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/divider-r4.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/divider-r4.svg" />
    <img src="./assets/blueprint/dark/divider-r4.svg" width="100%" alt="" />
  </picture>
</div>

### `02 // FEATURED SYSTEMS`

#### `SYS-01` · [Synapse](https://github.com/SirGusttavo/synapse) — Autonomous AI Workspace

<div align="center">
  <a href="https://github.com/SirGusttavo/synapse">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/bp-synapse.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/bp-synapse.svg" />
      <img src="./assets/blueprint/dark/bp-synapse.svg" width="100%" alt="DWG-02A — Arquitetura do Synapse" />
    </picture>
  </a>
</div>

Plataforma de execução e orquestração governada para agentes de IA em **TypeScript / Node.js**.  
**`main` (Fases 0–2):** `PolicyEngine` (*default-deny*), `WorkspaceLock` (RWLock FIFO), 7 ferramentas de arquivos + 13 Git e auditoria em `node:sqlite` + Pino. **Em desenvolvimento:** `Agent Gateway` (Antigravity, Codex, Claude), `Planner` DAG, `MemoryStore`, `ContextBridge` e MCP STDIO.

`TypeScript` · `Node.js` · `SQLite` · `Zod` · `Pino` · `Antigravity` · `Codex` · `Claude` · `MCP`

---

#### `SYS-02` · [VISCONF](https://github.com/SirGusttavo/python_automation_process/tree/main/Visconf) — BOM Explosion & Material Planning Engine

<div align="center">
  <a href="https://github.com/SirGusttavo/python_automation_process/tree/main/Visconf">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/bp-visconf.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/bp-visconf.svg" />
      <img src="./assets/blueprint/dark/bp-visconf.svg" width="100%" alt="DWG-02B — Fluxo de processamento de BOM do VISCONF" />
    </picture>
  </a>
</div>

Ferramenta em Python para cruzamento de produção, estoque e listas técnicas (BOM) do SAP com geração automatizada de relatórios de insumos e pallets (`SAP + Planilhas → BOM → Necessidades → Materiais → Relatório`). Redução observada de **aproximadamente 40 min para 2 min (95%)**.

`Python` · `SAP GUI Scripting` · `openpyxl` · `xlwings` · `Tkinter`

---

#### `SYS-03` · [The Cube](https://the-cube-portfolio.vercel.app) — Interactive 3D Developer Portfolio

<div align="center">
  <a href="https://the-cube-portfolio.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/bp-the-cube.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/bp-the-cube.svg" />
      <img src="./assets/blueprint/dark/bp-the-cube.svg" width="100%" alt="DWG-02C — Arquitetura modular do The Cube" />
    </picture>
  </a>
</div>

Portfólio interativo em 3D com cubo modular de 56 blocos, Project Explorer, terminal CLI integrado, Skill Map e Recruiter Mode. ([Live Demo](https://the-cube-portfolio.vercel.app) · [Código-fonte](https://github.com/SirGusttavo/the-cube-portfolio))

`Next.js` · `React` · `TypeScript` · `Three.js / R3F` · `Tailwind CSS`

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint/dark/footer-r4.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint/light/footer-r4.svg" />
    <img src="./assets/blueprint/dark/footer-r4.svg" width="100%" alt="Engineering Systems — SirGusttavo" />
  </picture>
</div>
