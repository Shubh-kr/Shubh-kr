<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=B85C2C&height=150&section=header&text=Shubham%20Kumar&fontSize=48&fontColor=FFFFFF&fontAlignY=42&desc=Senior%20Data%20Scientist%20%C2%B7%20Bengaluru&descAlignY=68&descSize=16" width="100%" alt="Shubham Kumar, Senior Data Scientist, Bengaluru"/>

<a href="https://github.com/Shubh-kr/pharma-mmm-agent"><img src="https://readme-typing-svg.demolab.com?font=DM+Mono&size=17&pause=1200&color=B85C2C&center=true&vCenter=true&width=640&lines=Teaching+an+LLM+agent+to+allocate+pharma+ad+budgets;Bayesian+MMM+%C2%B7+adstock+%C2%B7+Hill+saturation+%C2%B7+PyMC;Making+black-box+models+explain+themselves" alt="Typing animation: what I'm building right now"/></a>

**Right now I'm wiring a LangChain agent onto a Bayesian Marketing Mix Model, so it can tell a pharma brand team where its next dollar should go.**
**Before that, six-plus years of shipping ML in healthcare, pharma marketing and finance, with a soft spot for models that can explain their own decisions.**

[Featured work](#-the-playground) · [Side quest](#-current-side-quest) · [Stack](#-the-toolbox) · [Off the clock](#-off-the-clock) · [Say hi](#-say-hi)

</div>

---

## 🧪 The Playground

<table>
<tr>
<td width="50%" valign="top">

### 💊 [pharma-mmm-agent](https://github.com/Shubh-kr/pharma-mmm-agent)

An agentic **Marketing Mix Model** for vaccine and pharma campaign spend.
A LangChain planner calls the modelling tools, then an LLM writes the insight narrative.

- Geometric adstock + Hill saturation transforms
- Bayesian MMM in **PyMC** (90% HDI) and a hierarchical model across 6 US territories (R̂ ≈ 1.005)
- **SLSQP** budget optimiser, served through a 9-tab Streamlit dashboard
- Docker + GitHub Actions CI (ruff, smoke tests)

<sub>Built on synthetic data and not yet validated on real claims. The README says so too.</sub>

![PyMC](https://img.shields.io/badge/PyMC-0f0e0c?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-B85C2C?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-1a4d3a?style=for-the-badge&logo=streamlit&logoColor=white)

</td>
<td width="50%" valign="top">

<a href="https://github.com/Shubh-kr/pharma-mmm-agent"><img src="https://github.com/Shubh-kr/pharma-mmm-agent/raw/main/assets/demo.gif" width="100%" alt="Demo of the pharma-mmm-agent Streamlit dashboard"/></a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ✂️ [text-summarizer-api](https://github.com/Shubh-kr/text-summarizer-api)

HuggingFace **BART** wrapped in a FastAPI service, with a Streamlit front end, pytest suite and a Dockerfile.
A small project, but every piece needed to ship it is there.

```bash
curl -X POST localhost:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "<paste a long article>"}'
```

![FastAPI](https://img.shields.io/badge/FastAPI-0f0e0c?style=for-the-badge&logo=fastapi&logoColor=white)
![HuggingFace](https://img.shields.io/badge/BART-B85C2C?style=for-the-badge&logo=huggingface&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-1a4d3a?style=for-the-badge&logo=docker&logoColor=white)

</td>
<td width="50%" valign="top">

### 🔍 [Model_Interpretability](https://github.com/Shubh-kr/Model_Interpretability)

Black-box algorithms, explained. Notebooks that take an opaque model apart with **SHAP**, **LIME** and **DALEX**, so stakeholders can see *why* a prediction happened.

Its companion piece is [CreditRiskModelling](https://github.com/Shubh-kr/CreditRiskModelling), a credit-scoring pipeline built to industry conventions, where explainability is a requirement.

![SHAP](https://img.shields.io/badge/SHAP-0f0e0c?style=for-the-badge)
![LIME](https://img.shields.io/badge/LIME-B85C2C?style=for-the-badge)
![DALEX](https://img.shields.io/badge/DALEX-1a4d3a?style=for-the-badge)

</td>
</tr>
</table>

<details>
<summary><b>More from the workbench</b> (NLP, EDA, MLOps and the classics)</summary>
<br>

| Repo | What you'll find |
|---|---|
| [ad-spend-causal-inference](https://github.com/Shubh-kr/ad-spend-causal-inference) | Causal inference on advertising spend: notebooks, data and outputs |
| [End-to-end-ML](https://github.com/Shubh-kr/End-to-end-ML) | A leakage-safe ML pipeline with auto-generated run reports, deployed as a microservice API |
| [UnderstandingNLP](https://github.com/Shubh-kr/UnderstandingNLP) | NLP from bag-of-words to transformers, explained in plain language |
| [Topic-modelling](https://github.com/Shubh-kr/Topic-modelling) | Finding latent themes in text with LDA and visual topic maps |
| [AutomatedEDA](https://github.com/Shubh-kr/AutomatedEDA) | Faster exploratory analysis with automated profiling in Python and R |
| [MachineLearningUsingPython](https://github.com/Shubh-kr/MachineLearningUsingPython) | Core ML notebooks: classification, regression, clustering, ensembles (forked 14×) |
| [MLOps](https://github.com/Shubh-kr/MLOps) | MLOps fundamentals |
| [LeetCode](https://github.com/Shubh-kr/LeetCode) | Problems with step-by-step explanations |

</details>

---

## 🗺 Current Side Quest

> [!TIP]
> **Leveling up on the GenAI stack:** RAG pipelines, vector databases and LLM fine-tuning. The plan is to move from "the LLM writes a summary of the model" to "the LLM *is* part of the decision loop". `pharma-mmm-agent` is the testbed for that.

> [!IMPORTANT]
> **Open to conversations** about explainable ML, marketing-mix and causal measurement, or GenAI systems that have to hold up under enterprise scrutiny.

---

## 🧰 The Toolbox

<details>
<summary><b>Full stack, grouped by job</b></summary>
<br>

**Modelling:**
![Python](https://img.shields.io/badge/Python-0f0e0c?style=flat-square&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-0f0e0c?style=flat-square&logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-0f0e0c?style=flat-square)
![PyMC](https://img.shields.io/badge/PyMC-0f0e0c?style=flat-square)
![HuggingFace](https://img.shields.io/badge/HuggingFace-0f0e0c?style=flat-square&logo=huggingface&logoColor=white)
![BERT](https://img.shields.io/badge/BERT-0f0e0c?style=flat-square)

**GenAI & LLMs:**
![LangChain](https://img.shields.io/badge/LangChain-B85C2C?style=flat-square)
![OpenAI](https://img.shields.io/badge/OpenAI-B85C2C?style=flat-square&logo=openai&logoColor=white)
![RAG](https://img.shields.io/badge/RAG%20Pipelines-B85C2C?style=flat-square)
![Vector DBs](https://img.shields.io/badge/Vector%20DBs-B85C2C?style=flat-square)

**Shipping it:**
![FastAPI](https://img.shields.io/badge/FastAPI-1a4d3a?style=flat-square&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1a4d3a?style=flat-square&logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-1a4d3a?style=flat-square&logo=docker&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-1a4d3a?style=flat-square&logo=mlflow&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-1a4d3a?style=flat-square&logo=amazonaws&logoColor=white)
![Dataiku](https://img.shields.io/badge/Dataiku-1a4d3a?style=flat-square)

**Explaining it:**
![SHAP](https://img.shields.io/badge/SHAP-3a3830?style=flat-square)
![LIME](https://img.shields.io/badge/LIME-3a3830?style=flat-square)
![Power BI](https://img.shields.io/badge/Power%20BI-3a3830?style=flat-square&logo=powerbi&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-3a3830?style=flat-square&logo=postgresql&logoColor=white)

</details>

<details>
<summary><b>GitHub stats</b></summary>
<br>
<div align="center">
  <img height="160" src="https://github-readme-stats.vercel.app/api?username=Shubh-kr&show_icons=true&hide_border=true&title_color=B85C2C&icon_color=B85C2C&text_color=3a3830&bg_color=f7f4ef" alt="GitHub stats"/>
  <img height="160" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Shubh-kr&layout=compact&hide_border=true&title_color=B85C2C&text_color=3a3830&bg_color=f7f4ef" alt="Top languages"/>
</div>
</details>

---

## ☕ Off the Clock

<table>
<tr>
<td width="50%" valign="top">

**🎙 Favourite weird build**
An emotion-detection system that listened to meeting audio. It worked *scarily* well, and that is exactly why model explainability became my thing.

</td>
<td width="50%" valign="top">

<!-- TODO(Shubham): swap in something personal. Ideas: current book, desk setup, a sport you follow, chess rating. -->
**📚 Currently reading**
_Ask me. It's probably about Bayesian statistics._

</td>
</tr>
</table>

---

## 👋 Say Hi

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0f0e0c?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/shabam23)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-B85C2C?style=for-the-badge&logo=googlechrome&logoColor=white)](https://shubh-kr.github.io/shubham-resume/)
[![Resume](https://img.shields.io/badge/Resume-PDF-1a4d3a?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](ShubhamKumar_Resume_T.pdf)
[![Email](https://img.shields.io/badge/Email-Reach%20Out-3a3830?style=for-the-badge&logo=gmail&logoColor=white)](mailto:shubham.mle@gmail.com)

<img src="https://capsule-render.vercel.app/api?type=waving&color=B85C2C&height=90&section=footer" width="100%" alt=""/>

<sub><i>"Data is a story waiting to be told. I build the models that make it speak."</i></sub>

</div>
