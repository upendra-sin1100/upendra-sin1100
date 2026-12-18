<!--
  README.md — github.com/upendra-sin1100/upendra-sin1100
  Self-updating profile powered by GitHub Actions:
  - .github/workflows/update-profile.yml -> .github/scripts/generate_profile_svgs.py
  - .github/workflows/snake.yml -> Platane/snk contribution snake
-->

<a id="top"></a>

<div align="center">

<!-- ╔══════════════════════════════════════════════════════╗ -->
<!--  HERO BANNER                                            -->
<!-- ╚══════════════════════════════════════════════════════╝ -->

<img src="./assets/hero-banner.svg" width="100%" alt="Upendra Singh Tomar — ML Systems, From-Scratch LLMs, Full-Stack AI" />

<br/>

<!-- Animated typing tagline -->
<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=2800&pause=1100&color=A78BFA&center=true&vCenter=true&width=760&lines=Training+LLMs+from+scratch+%E2%80%94+27M+%26+30M+Llama+architectures;From+custom+BPE+tokenizers+to+FastAPI+%26+React+UIs;Fine-tuning+Llama+3+8B+%2B+RAG+retrieval+pipelines;Real-time+triage%2C+NLP+%26+full-stack+ML+systems" alt="Typing animation" />
</a>

<br/>

<!-- Primary status & quick-nav badges -->
<a href="https://upendra-singh-tomar.vercel.app"><img src="https://img.shields.io/badge/Portfolio-upendra--singh--tomar-7c3aed?style=for-the-badge&labelColor=0d1117&logo=vercel&logoColor=c4b5fd" alt="Portfolio" /></a>
<a href="https://huggingface.co/UpendraTomar"><img src="https://img.shields.io/badge/Hugging_Face-UpendraTomar-FFD21E?style=for-the-badge&labelColor=0d1117&logo=huggingface&logoColor=FFD21E" alt="Hugging Face" /></a>
<img src="https://komarev.com/ghpvc/?username=upendra-sin1100&style=for-the-badge&color=7c3aed&labelColor=0d1117&label=PROFILE+VIEWS" alt="Profile Views" />
<img src="https://img.shields.io/github/followers/upendra-sin1100?style=for-the-badge&color=7c3aed&labelColor=0d1117&label=FOLLOWERS" alt="Followers" />
<img src="https://img.shields.io/badge/OPEN_TO-COLLABORATIONS-34d399?style=for-the-badge&labelColor=0d1117" alt="Open to Collaborations" />

<br/><br/>

<img src="./assets/divider-purple.svg" width="100%" alt="divider" />

</div>

<br/>

## 📟 `~/whoami --verbose`

<table width="100%">
<tr>
<td width="60%" valign="top">

```yaml
upendra@gwalior ➜ ~
───────────────────────────────────────────────────────────
host        : Institute of Technology & Management, Gwalior
degree      : B.Tech — Data Science, 4th Year / 7th Sem
uptime      : Sep 2023 → May 2027  (in progress)
shell       : python3, mostly past midnight
models      : 4 published on Hugging Face (UpendraTomar)
papers      : 2 published — IIP Series Vol.6 · IJAMRED
focus       : From-Scratch LLMs · RAG · FastAPI · Full-Stack ML

progress    : ████████████████░░  7 / 8 semesters — 87.5%
───────────────────────────────────────────────────────────
$ whoami
> builder, researcher, night-owl debugger
```

</td>
<td width="40%" valign="top">

### ⚡ Engineering Snapshot

- 🧠 **LLMs from scratch** — custom BPE tokenizers, PyTorch / `llama2.c` pretraining, SFT & eval harnesses
- 🔬 **Applied ML & NLP** — unsupervised clustering, risk scoring, NLTK summarization & RAG pipelines
- ⚙️ **Full-stack delivery** — FastAPI & PostgreSQL/Supabase backends wired to React/Vite & Streamlit UIs
- 📄 **Published research** — 2 peer-reviewed papers spanning supply-chain decision intelligence & generative MOF design

</td>
</tr>
</table>

<br/>

<div align="center">
<img src="./assets/divider-purple.svg" width="100%" alt="divider" />
</div>

<br/>

## 🚀 Featured Work

### 🧠 Language Models & AI Research

<table>
<tr>
<td width="50%" valign="top">

#### 🗣️ Bilingual 30M LLM *(From Scratch)*
> **PyTorch · Custom 24K BPE · Pretraining + SFT**

`30.46M`-parameter Llama-style decoder LM trained from scratch on English, Hindi, Hinglish, and Python (`bfloat16`). Includes a custom Devanagari-aware byte-level BPE tokenizer, SFT stages, unit-tested code eval (`13/29` pass@1), and a local Gradio + CLI demo (`257+` HF Hub downloads).

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/bilingual-30m-llm)
[![Model](https://img.shields.io/badge/HF_Model-257+_Downloads-FFD21E?style=flat-square&logo=huggingface&logoColor=black)](https://huggingface.co/UpendraTomar/bilingual-30m-llm)

</td>
<td width="50%" valign="top">

#### 📖 TinyStories GPT *(27M From Scratch)*
> **llama2.c · SentencePiece BPE · Gradio Space**

`27M`-parameter Llama-style LM (`8L · 512d · 8H · 256 ctx`) trained from scratch on `655M+` TinyStories tokens remotely on an RTX 4050 (6 GB) over Tailscale & SSH, achieving `1.1226` validation loss. Deployed for live CPU inference on Hugging Face Spaces.

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/tinystories-gpt-from-scratch)
[![Live Space](https://img.shields.io/badge/Live_Demo-HF_Space-7c3aed?style=flat-square&logo=huggingface&logoColor=white)](https://huggingface.co/spaces/UpendraTomar/tinystories-demo)
[![Model](https://img.shields.io/badge/Model-tinystories--27m-FFD21E?style=flat-square&logo=huggingface&logoColor=black)](https://huggingface.co/UpendraTomar/tinystories-27m)

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 🏛️ IthaisaAI — Indian History LLM
> **Llama 3 8B · UnslothAI · RAG · Streaming UI**

Fine-tuned Llama 3 8B Instruct using UnslothAI quantization (`llama-indian-history-v2`), paired with prompt-engineered RAG retrieval and streaming generation for grounded historical Q&A.

[![Model](https://img.shields.io/badge/HF_Model-llama--indian--history--v2-FFD21E?style=flat-square&logo=huggingface&logoColor=black)](https://huggingface.co/UpendraTomar/llama-indian-history-v2)

</td>
<td width="50%" valign="top">

#### ☕ Caffeine & Sleep Quality Predictor
> **FastAPI · React · Random Forest · Supabase**

Full-stack ML app predicting personal sleep quality from 9 health features and a live debounced (`300ms`) Supabase PostgreSQL drink catalog search (`ILIKE`), complete with BMI calculator and production REST API.

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/caffeine-sleep-predictor)
[![API Docs](https://img.shields.io/badge/API-FastAPI_Docs-009688?style=flat-square&logo=fastapi&logoColor=white)](https://caffeine-sleep-predictor.onrender.com/docs)

</td>
</tr>
</table>

<br/>

### ⚙️ Full-Stack ML & Production Web Systems

<table>
<tr>
<td width="50%" valign="top">

#### 📰 UpFeed — AI News Aggregator
> **FastAPI · React · Vite · NLTK · Supabase**

Multi-genre news reader pulling trending stories across Tech, Science, AI/ML & World News with NLTK article extraction and auto-summarization, Text-to-Speech playback, dark mode, and Supabase-synced bookmark collections.

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/UP-Feed)
[![Live App](https://img.shields.io/badge/Live_App-Vercel-7c3aed?style=flat-square&logo=vercel&logoColor=white)](https://up-feed.vercel.app/)

</td>
<td width="50%" valign="top">

#### 🖥️ AI IDE — Browser Code Editor
> **React · Vite · FastAPI · WebSockets**

Browser-based IDE with AI-assisted code generation, live interactive terminal, and decoupled React + FastAPI architecture for rapid in-browser development workflows.

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/Ai-IDE)
[![Live App](https://img.shields.io/badge/Live_App-Vercel-7c3aed?style=flat-square&logo=vercel&logoColor=white)](https://ai-ide-puce.vercel.app)

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 🏥 Disease X Command Center
> **Streamlit · PostgreSQL · Supabase · Logistic Regression**

Pandemic response & real-time hospital triage system: scores patient risk (`0–100%`) on admission, auto-deducts critical resources via DB triggers, fires inventory alerts, and enforces surge protection at `95%+` capacity.

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/Disease_X_Project)
[![Live App](https://img.shields.io/badge/Live_App-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://disease-x-project.streamlit.app/)

</td>
<td width="50%" valign="top">

#### 📄 Resume Analyzer *(Unsupervised ML)*
> **Python · Scikit-Learn · TF-IDF · MiniBatch K-Means**

Hybrid resume section classifier trained on `78,670` resumes with `pypdf` parsing and confidence-gated keyword fallback to route ambiguous lines cleanly to structured categories.

[![Repo](https://img.shields.io/badge/GitHub-Repo-181717?style=flat-square&logo=github)](https://github.com/upendra-sin1100/Resume-Analyzer-with-unsupervised-learning)
[![Live App](https://img.shields.io/badge/Live_App-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://resume-analyzer-with-unsupervised-learning.streamlit.app/)

</td>
</tr>
</table>

<details>
<summary><b>📂 More Repositories &amp; Active Experiments</b></summary>
<br/>

| Project | Stack / Focus | Links |
| :--- | :--- | :--- |
| **SewaSetu** | Old Age Pension citizen portal, admin workflow & SMS OTP gateway (`Flask · PostgreSQL · Docker`) | [Repo](https://github.com/upendra-sin1100/SewaSetu) |
| **Personal Portfolio** | Dark motion-driven SPA with `Cmd/Ctrl+K` command palette (`React · Vite · Tailwind · Framer Motion`) | [Repo](https://github.com/upendra-sin1100/Portfolio) · [Live](https://upendra-singh-tomar.vercel.app) |
| **DCASE 2026 Project** | Acoustic scene & audio ML exploration | [Repo](https://github.com/upendra-sin1100/DCASE_2026_project) |
| **All Repositories** | Browse full source code, notebooks & experiments | [GitHub Repos](https://github.com/upendra-sin1100?tab=repositories) |

</details>

<br/>

<div align="center">
<img src="./assets/divider-purple.svg" width="100%" alt="divider" />
</div>

<br/>

## 🧬 `~/tech-stack`

<div align="center">

| Domain | Technologies |
| :--- | :--- |
| **Languages** | <img src="https://skillicons.dev/icons?i=python,javascript,typescript,bash&theme=dark" alt="Languages" /> |
| **AI / ML & LLMs** | <img src="https://skillicons.dev/icons?i=pytorch,tensorflow&theme=dark" alt="PyTorch and TensorFlow" /> <br/> <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face" /> <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn" /> <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" /> <img src="https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio" /> <img src="https://img.shields.io/badge/RAG_%26_SFT-7c3aed?style=for-the-badge" alt="RAG and SFT" /> |
| **Backend & APIs** | <img src="https://skillicons.dev/icons?i=fastapi,flask,nodejs,express&theme=dark" alt="Backend" /> <br/> <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" /> <img src="https://img.shields.io/badge/WebSockets-000000?style=for-the-badge&logo=socketdotio&logoColor=white" alt="WebSockets" /> <img src="https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white" alt="JWT" /> |
| **Frontend** | <img src="https://skillicons.dev/icons?i=react,nextjs,vite,tailwind,html,css&theme=dark" alt="Frontend" /> |
| **Data, Cloud & Ops** | <img src="https://skillicons.dev/icons?i=postgres,supabase,mongodb,aws,docker,nginx,vercel,linux,git&theme=dark" alt="Data and Cloud" /> |

</div>

<br/>

<div align="center">
<img src="./assets/divider-purple.svg" width="100%" alt="divider" />
</div>

<br/>

## 🎓 Education & Publications

<table>
<tr>
<td colspan="2" valign="top">

🏫 **Institute of Technology & Management, Gwalior, MP**  
`B.Tech in Data Science` · Sep 2023 → May 2027 (expected) · 4th Year, 7th Semester

**Core Coursework:** `Programming in Python` · `Data Structures & Algorithms` · `Machine Learning` · `Deep Learning` · `Data Science` · `Artificial Intelligence` · `Database Management` · `Computer Networks`

</td>
</tr>
<tr>
<td width="50%" valign="top">

📄 **Data-Driven Sustainability in Pharmaceutical Logistics**  
*IIP Series Vol. 6*

Cognitive decision intelligence framework for reducing medical waste and improving resilience across pharmaceutical supply chains.

</td>
<td width="50%" valign="top">

📄 **Inverse Design: Generative AI for Carbon Capture Materials (MOFs)**  
*IJAMRED — Nov–Dec 2025*

Explored generative AI approaches for inverse design of Metal-Organic Frameworks optimized for carbon capture efficiency.

</td>
</tr>
</table>

<br/>

<div align="center">
<img src="./assets/divider-purple.svg" width="100%" alt="divider" />
</div>

<br/>

## 📊 `~/telemetry --live`

> Auto-updated daily via [GitHub Actions](.github/workflows/update-profile.yml) from GitHub &amp; Hugging Face APIs.

<div align="center">

<table>
<tr>
<td width="50%" align="center"><img src="./assets/stats-overview.svg" width="100%" alt="Engineering and Research Telemetry" /></td>
<td width="50%" align="center"><img src="./assets/languages-card.svg" width="100%" alt="Language Footprint" /></td>
</tr>
</table>

<img src="./assets/activity-pulse.svg" width="100%" alt="52-Week Contribution Velocity" />

<br/><br/>

<!-- Snake contribution animation — generated daily by .github/workflows/snake.yml -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/upendra-sin1100/upendra-sin1100/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/upendra-sin1100/upendra-sin1100/output/github-contribution-grid-snake.svg" />
  <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/upendra-sin1100/upendra-sin1100/output/github-contribution-grid-snake.svg" width="100%" />
</picture>

</div>

<br/>

<div align="center">
<img src="./assets/divider-purple.svg" width="100%" alt="divider" />
</div>

<br/>

## 📡 `~/connect --all`

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-7c3aed?style=for-the-badge&logo=vercel&logoColor=white)](https://upendra-singh-tomar.vercel.app)
[![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/UpendraTomar)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/upendra-singh-tomar-222a41312/)
[![X / Twitter](https://img.shields.io/badge/X_%28Twitter%29-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/UpendraTomar_11)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://instagram.com/upendratomar.11)
[![Gmail](https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:upendratomar1100@gmail.com)

<br/><br/>

```text
$ echo "the best model is the one that generalizes — in ML and in life."
> true
```

<br/>

<a href="#top">⬆ back to top</a>

</div>
