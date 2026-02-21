# Product Requirements Document (PRD)
## Fake Scholarship & Internship Scam Detector

## 1) Executive Summary
This product helps students detect fake scholarships, internships, and offer-letter scams before they share money, documents, or personal data. It combines URL checks, text analysis, entity verification, and community reports into one explainable risk score.

**Core strategy:** Start with a simple, high-quality MVP (great UX + robust backend + minimal tech debt), then expand into bots, multilingual support, and advanced intelligence.

---

## 2) Problem Statement
Students discover opportunities from untrusted channels (WhatsApp, Telegram, social media, unknown websites), but they lack fast and reliable verification tools tailored to education and entry-level hiring.

Current gaps:
- Generic anti-scam tools are not student-specific.
- Existing tools rarely combine URL + text + institutional verification + community reports.
- Students need explainable decisions, not opaque verdicts.

---

## 3) Validation Summary
### Why this idea is valid
- Fraud volume in this segment is large and rising.
- Student-targeted scams are repetitive and signal-rich (fees, urgency, fake domains, unverified entities).
- There is no dominant India-focused, student-first trust platform covering scholarship + internship workflows end-to-end.

### Feasibility signal
- MVP can be built with proven components: Safe Browsing, WHOIS/SSL checks, TF-IDF classifiers, and moderated reporting.
- The architecture can begin as a modular monolith and scale incrementally without rewrite.

---

## 4) Product Vision, Goals, and Non-Goals
### Vision
Be the default “trust check” layer for students evaluating scholarships and internships.

### 12-month goals
1. Achieve high-risk precision above 90%.
2. Reduce scam engagement among active users by 40%+.
3. Reach institutional adoption (placement cells/NGOs).
4. Maintain explainable evidence for every decision.

### Non-goals (initial)
- Not a legal adjudication platform.
- Not a full antivirus product.
- Not fully automated enforcement/takedown from day one.

---

## 5) Personas and JTBD
1. **Student (primary):** “Tell me quickly if this opportunity is risky and why.”
2. **Job seeker graduate:** “Verify internship/offer authenticity before paying or sharing docs.”
3. **Placement officer:** “Screen opportunities before sharing with students.”
4. **Parent:** “Validate suspicious links forwarded to my child.”

---

## 6) Feature Inventory (Complete)
### A. Detection & Verification
- URL scanner (domain age, SSL, reputation, redirects, typo/homograph)
- NLP text scanner (pressure language, fee request, vague role, urgency)
- Email/domain mismatch checks
- Entity verification (AICTE/UGC/gov portals/company registry)
- Screenshot OCR analysis
- Offer-letter PDF verifier

### B. Community Intelligence
- Anonymous reporting
- Voting/verification
- Searchable scam history (URL/company/phone/email)
- Live scam feed
- Scam alert subscriptions

### C. Education & UX
- Explainable risk score + reason codes
- Interactive scam checklist
- Quiz + scam walkthroughs
- Regional language support
- Browser extension trust badge

### D. Channels & Integrations
- Web application
- Telegram bot
- WhatsApp integration
- College dashboard
- Public API

---

## 7) Phased Plan (Simple First, Then Complex)
## Phase 1 — MVP (8–10 weeks)
**Objective:** Deliver a reliable core product with strong UI/UX and scalable fundamentals, while keeping complexity low.

**In-scope features**
1. Web app with three input modes: URL, text, screenshot upload.
2. Explainable risk output: score, band, reasons, confidence.
3. URL intelligence: WHOIS/domain age, SSL checks, Safe Browsing, redirect chain flags.
4. NLP baseline: TF-IDF + Logistic Regression (calibrated).
5. Basic entity verification against trusted registries.
6. Anonymous reporting + searchable reports.
7. Basic moderation console.

**Engineering scope**
- Modular monolith backend (FastAPI).
- PostgreSQL + Redis.
- Async workers for OCR and external API calls.
- Docker Compose local deployment.
- Basic monitoring + audit logging.

**Out of scope in Phase 1**
- Browser extension, bots, multilingual UI, advanced offer-letter forensics.
- Microservice decomposition.

## Phase 2 — Trust Network (6–8 weeks)
1. Community voting/reputation system.
2. Placement-cell dashboard with bulk checks.
3. Alert subscriptions and campaign clustering.
4. Improved entity evidence handling.
5. Model upgrade trial (Random Forest/XGBoost).

## Phase 3 — Channel Expansion (8–10 weeks)
1. Browser extension.
2. Telegram + WhatsApp interfaces.
3. Regional language support (start with 3 languages).
4. Offer-letter PDF verification pipeline.

## Phase 4 — Intelligence & Scale (ongoing)
1. Drift monitoring + active learning.
2. Advanced OCR/entity linking.
3. Institutional API ecosystem.
4. Rule + ML hybrid optimization per segment.

---

## 8) Functional Requirements
### FR-1: Analyze Opportunity
Input: URL/text/screenshot/PDF (later phases).
Output: `risk_score`, `risk_band`, `confidence`, `reasons[]`, `evidence[]`, recommended next steps.

### FR-2: URL Intelligence
- Domain age, registrar signals, SSL validity, reputation API checks.
- Redirect behavior and suspicious pattern detection.

### FR-3: Text Intelligence
- Detect scam language markers and suspicious contact/payment asks.

### FR-4: Entity Verification
- Match claims to official registries and domain identity.

### FR-5: Community
- Report, search, vote, and moderation workflows.

### FR-6: Education
- Checklist, red-flag examples, and quiz module.

### FR-7: Institutional Operations
- Bulk analysis, role-based dashboard, exportable reports.

---

## 9) Non-Functional Requirements
- **Latency:** p95 < 4s for URL/text checks.
- **Availability:** 99.5% for MVP.
- **Security:** TLS, encrypted secrets, hashed PII where possible.
- **Privacy:** retention policy, deletion workflow, anonymized analytics.
- **Explainability:** always return human-readable reasons.
- **Tech debt control:** clear module boundaries, migrations, API versioning.

---

## 10) High-Level Architecture (Laptop-Friendly + Scalable)
## 10.1 Phase-1 topology (single machine)
- Frontend: Next.js
- Backend API: FastAPI (modular monolith)
- Worker: Celery
- DB: PostgreSQL
- Cache/Queue: Redis
- File store: local disk (move to S3 later)
- Optional reverse proxy: Nginx

All services run via `docker compose` for local development and small deployments (few hundred users).

## 10.2 Internal module boundaries
1. `analysis_orchestrator`
2. `url_intel`
3. `nlp_scoring`
4. `entity_verification`
5. `community_reports`
6. `moderation`
7. `auth_roles`
8. `audit_evidence`

## 10.3 Scalability path (no rewrite)
1. Externalize Postgres/Redis to managed services.
2. Scale API and workers independently.
3. Add load balancer and object storage.
4. Extract high-load modules into microservices only when justified.
5. Add search index (OpenSearch) once report volume grows.

---

## 11) Data & ML Strategy
### Data
- Seed: public scam advisories + fake job datasets.
- Growth: user reports + institutional submissions.
- Labels: Legit / Suspicious / Scam / Unknown.

### Modeling
- Phase 1: TF-IDF + Logistic Regression baseline.
- Phase 2+: Random Forest/XGBoost with calibration.
- Imbalance handling: class weights, SMOTE where needed.
- Monitoring: precision/recall per risk band, false-positive review queue.

### Explainability
- Return top contributing signals per decision.
- Maintain evidence snapshots for moderation and dispute handling.

---

## 12) API Surface (MVP)
1. `POST /v1/analyze/url`
2. `POST /v1/analyze/text`
3. `POST /v1/analyze/file` (OCR)
4. `POST /v1/reports`
5. `GET /v1/reports/search`
6. `GET /v1/entities/verify`
7. `GET /v1/health`

Standard response includes score/band/reasons/evidence/confidence.

---

## 13) UX Requirements
- Non-technical verdict language.
- One-tap “Why flagged?” transparency.
- Show confidence + caveat (no binary certainty).
- Offer safe alternatives (official links).
- Reporting flow under 30 seconds.

---

## 14) Abuse, Legal, and Safety
- Advisory disclaimer (not legal proof).
- Moderation before high-visibility publication.
- Anti-defamation controls (evidence-first phrasing).
- Privacy rights: delete account/report requests.

---

## 15) Success Metrics
### Product
- MAU, checks/user, report rate, repeat usage.

### Model
- Precision/Recall/F1 by risk band.
- False-positive rate and dispute resolution time.

### Impact
- Self-reported scam prevention.
- Institutional adoption count.

---

## 16) Risks & Mitigations
1. **False positives:** confidence bands + transparent reasons + dispute workflow.
2. **API cost/rate limits:** caching + fallback providers.
3. **Evolving scams:** periodic retraining + campaign detection.
4. **Cold-start data:** seed corpus + institutional partnerships.
5. **Over-engineering risk:** modular monolith first, strict phase gates.

---

## 17) Immediate Next Steps (Execution Checklist)
1. Freeze Phase-1 scope and reason-code taxonomy.
2. Define DB schema + API contracts.
3. Implement modular monolith skeleton with Docker Compose.
4. Integrate URL checks + baseline NLP + report workflow.
5. Ship closed beta with 2–5 colleges; collect false-positive feedback.
