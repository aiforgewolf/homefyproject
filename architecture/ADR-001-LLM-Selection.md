# ADR-001: LLM Selection for Document Classification

**Status:** Accepted
**Date:** 2025-11-07
**Decision Makers:** Technical Architect, AI/ML Engineer, Product Manager
**Impacts:** AI/ML implementation, operating costs, classification accuracy

---

## Context

Homefy requires an AI model to classify uploaded documents (receipts, bills, medical records, etc.) and extract metadata (amounts, dates, merchants). The classification must be:

- **Accurate:** 80%+ accuracy across diverse document types
- **Fast:** <5 seconds per document
- **Cost-effective:** Minimize API costs during POC and MVP
- **Scalable:** Handle increasing document volume (100s → 1000s/day)

### Requirements

**Functional:**
- Classify documents into 15+ categories (receipt, invoice, medical bill, etc.)
- Extract metadata from financial documents (amount, date, merchant)
- Handle both images (JPG, PNG) and PDFs
- Provide confidence scores for classifications
- Support fallback classification methods

**Non-Functional:**
- Cost: <$50/month during POC (100 users, ~500 documents/month)
- Latency: p95 < 5 seconds per document
- Accuracy: 80%+ correct classification
- Availability: 99%+ uptime (for hosted solutions)

---

## Options Considered

### Option 1: Ollama with Llama 3.2 Vision (Local)

**Description:** Run Llama 3.2 Vision locally using Ollama on developer machine or dedicated server.

**Pros:**
- ✅ **Zero cost** - Completely free
- ✅ **Privacy** - Documents never leave infrastructure
- ✅ **No rate limits** - Process unlimited documents
- ✅ **Full control** - Can fine-tune model if needed
- ✅ **Latest model** - Llama 3.2 Vision is state-of-the-art (Sept 2024)
- ✅ **No vendor lock-in** - Open source model

**Cons:**
- ❌ **Infrastructure required** - Need GPU server (costs ~$20-50/month on RunPod/Vast.ai)
- ❌ **Slower inference** - ~8-15 seconds per image on CPU, ~2-4s on GPU
- ❌ **DevOps overhead** - Must manage server, updates, scaling
- ❌ **Limited support** - Community support only
- ❌ **Cold start issues** - Model loading takes 30-60 seconds
- ❌ **Uncertain accuracy** - Must validate on real documents

**Cost:**
- Development: $0 (run locally)
- Production: $20-50/month (GPU server rental)
- **Total Year 1:** ~$240-600

**Performance:**
- Latency: 8-15s (CPU), 2-4s (GPU)
- Accuracy: Unknown, must test (expect 75-85%)

---

### Option 2: Anthropic Claude Haiku API

**Description:** Use Claude Haiku API for vision-based document classification.

**Pros:**
- ✅ **Very low cost** - $0.25 per 1M input tokens (~$0.0005 per image)
- ✅ **Fast** - 1-3 seconds per document
- ✅ **High accuracy** - Claude models excel at document understanding
- ✅ **Proven reliability** - 99.9% uptime SLA
- ✅ **No infrastructure** - Fully managed service
- ✅ **Excellent API** - Well-documented, easy to integrate
- ✅ **Latest model** - Haiku updated regularly by Anthropic
- ✅ **Strong metadata extraction** - Excels at structured data extraction

**Cons:**
- ❌ **Ongoing cost** - Scales with usage (but very cheap)
- ❌ **Privacy concern** - Documents sent to third party
- ❌ **Rate limits** - 50 requests/minute (sufficient for POC)
- ❌ **Vendor lock-in** - Dependent on Anthropic
- ❌ **Network dependency** - Requires internet connection
- ❌ **API changes** - Subject to API changes/deprecations

**Cost:**
- Assume: 1000 image tokens per document, 500 text tokens response
- Per document: ~$0.0005 input + $0.0015 output = **$0.002**
- 500 docs/month: **$1/month**
- 10,000 docs/month (MVP scale): **$20/month**
- **Total Year 1 (MVP):** ~$240

**Performance:**
- Latency: 1-3 seconds
- Accuracy: 85-95% (based on Claude 3 benchmarks)

---

### Option 3: OpenAI GPT-4 Vision API

**Description:** Use GPT-4 Vision for document classification.

**Pros:**
- ✅ **High accuracy** - GPT-4V is extremely capable
- ✅ **Fast** - 2-4 seconds per document
- ✅ **Proven** - Widely used, battle-tested
- ✅ **Good documentation** - Extensive examples
- ✅ **Strong ecosystem** - Many libraries and tools

**Cons:**
- ❌ **Expensive** - ~10x cost of Claude Haiku
- ❌ **Privacy concern** - Documents sent to third party
- ❌ **Rate limits** - More restrictive than Claude
- ❌ **Vendor lock-in** - Dependent on OpenAI

**Cost:**
- Per document: ~$0.01 (high detail mode)
- 500 docs/month: **$5/month**
- 10,000 docs/month: **$100/month**
- **Total Year 1:** ~$1,200

**Performance:**
- Latency: 2-4 seconds
- Accuracy: 90-95%

---

### Option 4: Google Cloud Vision API + Vertex AI

**Description:** Use Google Cloud Vision for OCR + Vertex AI for classification.

**Pros:**
- ✅ **Good accuracy** - Vision API excels at OCR
- ✅ **GCP ecosystem** - If using GCP already
- ✅ **Structured output** - Good for receipts

**Cons:**
- ❌ **Complex** - Requires two services (Vision + Vertex AI)
- ❌ **Cost** - $1.50 per 1000 images for Vision API
- ❌ **Setup overhead** - More complex than other options
- ❌ **Vendor lock-in** - Dependent on GCP

**Cost:**
- 500 docs/month: **$2/month**
- 10,000 docs/month: **$30/month**
- **Total Year 1:** ~$360

---

## Decision

**Chosen Option: Claude Haiku API (Option 2)** with fallback to Ollama for development/testing.

### Rationale

1. **Best Cost/Performance Trade-off**
   - At $0.002 per document, Claude Haiku offers 10x better pricing than GPT-4V
   - Even at MVP scale (10K docs/month), costs only ~$20/month
   - 500x cheaper per document than human classification (~$1/document)

2. **Superior Accuracy for Document Understanding**
   - Claude models excel at document comprehension and structured extraction
   - Expected 85-95% accuracy based on benchmarks
   - Metadata extraction (amount, date, merchant) is a core strength

3. **Minimal Infrastructure Overhead**
   - No servers to manage, no GPU required
   - 99.9% uptime SLA means high reliability
   - Allows team to focus on product, not AI infrastructure

4. **Fast Time to Market**
   - API integration takes 1-2 days vs 1-2 weeks for Ollama setup
   - Well-documented API with SDKs
   - Proven in production at scale

5. **Scalability**
   - Rate limits (50 req/min) sufficient for POC and early MVP
   - Can upgrade to higher tiers if needed
   - Linear cost scaling as usage grows

6. **Privacy Risk Acceptable for POC/MVP**
   - Documents are not highly sensitive (receipts, bills)
   - Anthropic has strong privacy policies, no training on user data
   - Can migrate to self-hosted later if needed (Ollama option remains)

### Implementation

**Primary Path: Claude Haiku**
```python
import anthropic

client = anthropic.Anthropic(api_key=os.getenv("CLAUDE_API_KEY"))

async def classify_document(image_base64: str) -> Classification:
    message = client.messages.create(
        model="claude-haiku-20250110",
        max_tokens=500,
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": image_base64
                    }
                },
                {
                    "type": "text",
                    "text": CLASSIFICATION_PROMPT
                }
            ]
        }]
    )

    return parse_classification_response(message.content[0].text)
```

**Fallback Path: Ollama (Development)**
```python
import ollama

async def classify_document_ollama(image_path: str) -> Classification:
    response = ollama.chat(
        model="llama3.2-vision",
        messages=[{
            "role": "user",
            "content": CLASSIFICATION_PROMPT,
            "images": [image_path]
        }]
    )

    return parse_classification_response(response['message']['content'])
```

**Strategy:**
- Use Claude Haiku in production
- Use Ollama for local development (avoid API costs)
- Implement abstract interface to swap providers easily
- Monitor accuracy and costs closely

---

## Consequences

### Positive

- **Low barrier to entry:** Start using immediately with API key
- **Predictable costs:** $0.002 per document is very affordable
- **High quality:** Expected 85-95% accuracy enables good UX
- **Fast iteration:** Can focus on product features, not AI infrastructure
- **Proven technology:** Reduced technical risk

### Negative

- **Vendor dependency:** Reliant on Anthropic's API availability and pricing
- **Privacy trade-off:** Documents sent to third party (acceptable for POC)
- **Network dependency:** Classification requires internet connection
- **Cost scaling:** Costs grow linearly with usage (but still very cheap)

### Risks & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| API price increase | Medium | Medium | Monitor pricing, plan migration to Ollama if needed |
| Rate limiting at scale | Low | Medium | Implement queueing, upgrade API tier |
| Privacy concerns from users | Low | High | Provide opt-out for sensitive docs, plan self-hosted option |
| Classification accuracy <80% | Low | High | Implement feedback loop, fine-tune prompts, fallback to manual |
| API outage | Low | Medium | Implement retry logic, queue for later processing |

**Mitigation Plan:**
1. Monitor classification accuracy weekly
2. Track API costs in dashboard
3. Build abstraction layer to swap LLM providers
4. Maintain Ollama as backup option
5. Implement user feedback for misclassifications

---

## Review Timeline

- **Week 4 (POC completion):** Review accuracy metrics and costs
- **Month 3 (MVP launch):** Reassess based on actual usage patterns
- **Month 6:** Consider migration to self-hosted if costs or privacy concerns arise

---

## Alternatives Preserved

- **Ollama path maintained** in codebase for easy migration
- **Abstraction layer** allows switching providers without refactoring
- **Can run both** in parallel for A/B testing accuracy

---

**Decision Made By:** Technical Architect
**Approved By:** Product Manager, AI/ML Engineer
**Implementation Owner:** AI/ML Engineer, Backend Developer
