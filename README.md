# AI for Cybersecurity: Practical Python Labs

[![Test notebooks](https://github.com/Muthuuk/AI-for-Cybersecurity-Labs/actions/workflows/test-notebooks.yml/badge.svg)](https://github.com/Muthuuk/AI-for-Cybersecurity-Labs/actions/workflows/test-notebooks.yml)
![Licence](https://img.shields.io/badge/licence-MIT-green)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/START-HERE.ipynb)

Hands-on Python laboratories that run in Google Colab, one for each chapter of

**Ramachandran, M. *Guide to AI for Cybersecurity: Principles, Frameworks, and Practical Implementation*. Springer.** ([book page](https://link.springer.com/book/10.1007/978-3-032-17367-6))

They extend the [interactive online course](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/), which covers the concepts through narrated lessons, animations, scenarios and quizzes. The labs let students run, inspect, change and evaluate working AI security applications.

## How to use the labs

1. Click an **Open in Colab** badge below. The notebook opens in Google Colab in your browser; you only need a free Google account.
2. Run the cells in order with **Shift + Enter**, reading the explanation above each cell first.
3. When you have finished the worked lab, open the chapter's **student challenge** notebook and try the tasks.
4. To keep your work, use **File > Save a copy in Drive** in Colab.

New to Colab? Start with [START-HERE.ipynb](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/START-HERE.ipynb).

Every core lab runs on free, open or made-up data and standard Python libraries. **No paid services or API keys are needed.** You can also download the notebooks and run them in Jupyter on your own computer (`pip install -r requirements.txt`).

## The labs

| Ch | Chapter (online lessons) | Lab | Open |
|---|---|---|---|
| 1 | [Modern Threat Landscape and AI Opportunities](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch01/) | Explore real exploited-vulnerability data (CISA KEV), predict ransomware use, signatures vs behaviour, ALE business case | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-01/ch01_threat_landscape_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-01/ch01_student_challenge.ipynb) |
| 2 | [Cybersecurity Frameworks in the AI Era](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch02/) | NIST CSF 2.0 / ISO 27001 maturity scoring, risk-weighted roadmap, AI evidence classifier | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-02/ch02_frameworks_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-02/ch02_student_challenge.ipynb) |
| 3 | [AI Security Architecture and Infrastructure](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch03/) | Attack paths through an AI SOC architecture, zero-trust controls, secure data pipeline with poisoning detection | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-03/ch03_architecture_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-03/ch03_student_challenge.ipynb) |
| 4 | [Machine Learning for Threat Detection](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch04/) | Intrusion detection with machine learning: feature engineering, ensembles, alert thresholds, hunting a new attack, explaining alerts and evasion (Exercises 4.6-4.15) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-04/ch04_intrusion_detection_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-04/ch04_student_challenge.ipynb) |
| 5 | [Advanced Analytics and Threat Intelligence](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch05/) | Behaviour analytics on sign-in logs, a threat intelligence extractor with accuracy scoring, relationships, summaries and STIX 2.1 output (Lab Exercises 5.3-5.4) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-05/ch05_analytics_threat_intel_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-05/ch05_student_challenge.ipynb) |
| 6 | [AI Security Implementation Case Studies](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch06/) | A phishing detector from readiness check to pilot gates, drift and ROI: an end-to-end implementation case study (Exercises 6.1-6.5) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-06/ch06_phishing_case_study_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-06/ch06_student_challenge.ipynb) |
| 7 | [AI-Enhanced Secure SDLC and Secure Requirements Engineering](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch07/) | Automatically tag security requirements in a project specification: AI tagger, testability checker, gap analysis and traceability matrix (Exercises 7.3, 7.5) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-07/ch07_requirements_tagger_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-07/ch07_student_challenge.ipynb) |
| 8 | [Threat Modelling and Secure Design for AI-Enhanced Systems](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch08/) | A STRIDE threat generator from a simple system diagram: AI threats mapped to MITRE ATLAS, risk heat map, controls, design changes and expert validation (Labs 1-3) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-08/ch08_threat_modelling_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-08/ch08_student_challenge.ipynb) |
| 9 | [AI-Powered Secure Software Development and Static Code Analysis](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch09/) | AI vulnerability detection in source code: text matching vs structure-aware rules vs machine learning, a hybrid, and a pipeline security gate (Exercises 1-3, 6) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-09/ch09_code_vulnerability_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-09/ch09_student_challenge.ipynb) |
| 10 | [Security Testing, Validation and Deployment Automation](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch10/) | Fuzz-testing a small program: mutation and structure-aware fuzzing, coverage, crash triage, an AI choosing which tests to run first, and a regression gate | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-10/ch10_fuzzing_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-10/ch10_student_challenge.ipynb) |
| 11 | [Secure Software Development Frameworks and Standards](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch11/) | A gap checker against NIST SSDF and OWASP SAMM: AI-suggested evidence mapping, maturity profile, claims without evidence, roadmap and framework selection (Exercises 11.1, 11.2) | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-11/ch11_framework_gap_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-11/ch11_student_challenge.ipynb) |
| 12 | [Data Protection and Privacy in AI Systems](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch12/) | Find and remove personal data (checked patterns and an AI name finder), pseudonyms, k-anonymity, differential privacy against a differencing attack, and DP-SGD | [![Open lab in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-12/ch12_privacy_lab.ipynb) [Challenge](https://colab.research.google.com/github/Muthuuk/AI-for-Cybersecurity-Labs/blob/main/Chapter-12/ch12_student_challenge.ipynb) |
| 13 | [Application Security with Machine Learning](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch13/) | Detect web attack patterns (SQL injection, XSS) in request logs | Coming soon |
| 14 | [Secure Coding Best Practices for AI](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch14/) | Defending a chatbot against prompt injection, using a local model with no API key | Coming soon |
| 15 | [Automated Incident Response and Orchestration](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch15/) | AI incident response: triage and playbooks | Coming soon |
| 16 | [Ethics, Governance, Risks, Compliance and Sovereignty](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch16/) | A fairness check of a detection model, plus a model card | Coming soon |
| 17 | [AI Security and Adversarial Defences](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch17/) | Fooling and poisoning a small model, then defending it | Coming soon |
| 18 | [Future Directions and Emerging Threats](https://muthuuk.github.io/AI-for-Cybersecurity-Principles-and-Frameworks/ch18/) | A post-quantum cryptography demo or deepfake detection basics | Coming soon |

Each chapter folder contains:

* a **worked lab** notebook, which explains and runs a complete application step by step;
* a **student challenge** notebook, with tasks to modify and extend the application, self-checks and questions;
* any small data files the lab needs, with their source and licence.

## For lecturers

The labs are mapped to the book's chapters and to the exercises in the book's instructor manual, so they can be used for practical sessions, independent study or coursework. Each worked lab takes about 90 minutes and each challenge 60 to 90 minutes.

**Instructor solutions** (worked answers to every challenge, expected outputs and a marking guide) are available to lecturers at adopting institutions. Please email muthu.ramachandran@forti5.tech from your institutional address.

## Safe and responsible use

All attack examples in these labs use harmless, made-up text or deliberately simplified models. Nothing in the labs is working malware or targets real systems. Please use what you learn only on systems you own or have written permission to test.

## Citation

If you use these labs in teaching or research, please cite the book and this repository (see `CITATION.cff`).

## Licence

Code and notebooks: MIT licence (see `LICENSE`). Data files keep their own licences, listed in each chapter's `data/README.md`.

Maintainer: Prof Muthu Ramachandran, Forti5 Technologies Ltd and CAIDS, University of South Africa ([ORCID 0000-0002-5303-3100](https://orcid.org/0000-0002-5303-3100)).
