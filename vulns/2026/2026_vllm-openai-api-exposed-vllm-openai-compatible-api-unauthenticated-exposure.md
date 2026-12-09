---
title: 'vllm-openai-api-exposed: vLLM OpenAI-Compatible API - Unauthenticated Exposure'
cve: ''
severity: 中危
type: ''
vendor: vllm
product: vLLM
published: '2026-07-31'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/vllm-openai-api-exposed.yaml
biupoc_url: https://poc.biu.life/ti/JYSoItyF_Fmqq35wPoPHWg_C3fEsP2gMdDGFlClRgDV3mkNoorki427lbjdxeQAru7D5D8AVACCL9gtpE7Bkmso_PmsMeIDdmzD9fNDi_glFIC2F5ttX3fwEdz2ojaTyiF6s
references:
- https://github.com/vllm-project/vllm/security/advisories/GHSA-94f4-hr76-p5j6
- https://docs.vllm.ai/en/v0.19.1/usage/security/
- https://docs.vllm.ai/en/v0.17.0/usage/security/
- https://www.csoonline.com/article/4177711/fastapi-based-ai-tools-exposed-to-authentication-bypass-by-flaw-in-starlette-framework.html
- https://x41-dsec.de/lab/advisories/x41-2026-002-starlette/
- https://github.com/vllm-project/vllm/blob/main/docs/serving/openai_compatible_server.md
- https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/
- https://www.runpod.io/articles/guides/deploy-vllm-runpod-llm-inference
---

# vllm-openai-api-exposed: vLLM OpenAI-Compatible API - Unauthenticated Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JYSoItyF_Fmqq35wPoPHWg_C3fEsP2gMdDGFlClRgDV3mkNoorki427lbjdxeQAru7D5D8AVACCL9gtpE7Bkmso_PmsMeIDdmzD9fNDi_glFIC2F5ttX3fwEdz2ojaTyiF6s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：vLLM
- **收录日期**：2026-07-31
- **PoC 状态**：Public

## 描述

Detects a vLLM inference server exposing its OpenAI-compatible API without authentication. The /v1/models endpoint returns the list of served models and is reachable by any unauthenticated client, allowing model enumeration and unauthorized inference (resource abuse / cost and information exposure). vLLM does not enable an API key by default; it is only enforced when the server is started with --api-key.

## PoC

```yaml
id: vllm-openai-api-exposed

info:
  name: vLLM OpenAI-Compatible API - Unauthenticated Exposure
  author: fsoppelsa
  severity: medium
  description: |
    Detects a vLLM inference server exposing its OpenAI-compatible API without authentication. The /v1/models endpoint returns the list of served models and is reachable by any unauthenticated client, allowing model enumeration and unauthorized inference (resource abuse / cost and information exposure). vLLM does not enable an API key by default; it is only enforced when the server is started with --api-key.
  reference:
    - https://docs.vllm.ai/en/latest/serving/openai_compatible_server.html
    - https://github.com/vllm-project/vllm
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:L
    cvss-score: 6.5
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"vLLM"
    fofa-query: title="vLLM"
  tags: exposure,vllm,llm,ai,api,unauth,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/v1/models"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '"object"\s*:\s*"list"'

      - type: regex
        regex:
          - '"owned_by"\s*:\s*"vllm'
          - '"max_model_len"'
        condition: or

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200

    extractors:
      - type: json
        part: body
        json:
          - ".data[].id"
# digest: 4a0a004730450220567f1c4e7e8dea8284a2c802133f90f6fb381ead2d718f1056a18a42f1e1e451022100d5205e2a3b0d7dfb406f16e2995a43d1186fc1af82258bb16d8ca00aa9b1e032:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_vllm-openai-api-exposed-vllm-openai-compatible-api-unauthenticated-exposure.yaml`](../../pocs/2026/2026_vllm-openai-api-exposed-vllm-openai-compatible-api-unauthenticated-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/vllm-openai-api-exposed.yaml
- https://github.com/vllm-project/vllm/security/advisories/GHSA-94f4-hr76-p5j6
- https://docs.vllm.ai/en/v0.19.1/usage/security/
- https://docs.vllm.ai/en/v0.17.0/usage/security/
- https://www.csoonline.com/article/4177711/fastapi-based-ai-tools-exposed-to-authentication-bypass-by-flaw-in-starlette-framework.html
- https://x41-dsec.de/lab/advisories/x41-2026-002-starlette/
- https://github.com/vllm-project/vllm/blob/main/docs/serving/openai_compatible_server.md
- https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/
- https://www.runpod.io/articles/guides/deploy-vllm-runpod-llm-inference
