---
title: 'ollama-improper-authorization: Ollama - Improper Authorization'
cve: ''
severity: 中危
type: ''
vendor: ollama
product: Ollama
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ollama-improper-authorization.yaml
biupoc_url: https://poc.biu.life/ti/4Q9S1zWlE71CJjeyHT0kNPqwOzAD7zh_ouybtAbK8V4jd_UyhU_6tsYcGSLxtEinDhhX_gLVxY0xd2j_TYyLEttUGzU
references:
- https://pentest-tools.com/vulnerabilities-exploits/ollama-improper-authorization_28593
- https://nsfocusglobal.com/ollama-unauthorized-access-vulnerability-due-to-misconfiguration-cnvd-2025-04094/
- https://www.tenable.com/plugins/was/114328
- https://systemweakness.com/ollama-exposed-unauthenticated-access-vulnerability-could-leak-your-llm-models-996798a1082f
- https://vuldb.com/vuln/337393
- https://cibersafety.com/en/vulnerability-cve-api-ollama-authentication-omission/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/ef8a38808ff27066d1404238348a88dfc74a3b2f
---

# ollama-improper-authorization: Ollama - Improper Authorization

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Q9S1zWlE71CJjeyHT0kNPqwOzAD7zh_ouybtAbK8V4jd_UyhU_6tsYcGSLxtEinDhhX_gLVxY0xd2j_TYyLEttUGzU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Ollama
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected an exposed Ollama API without proper authorization, allowing unauthorized access to AI models and operations.

## PoC

```yaml
id: ollama-improper-authorization

info:
  name: Ollama - Improper Authorization
  author: 0x_Akoko
  severity: medium
  description: |
    Detected an exposed Ollama API without proper authorization, allowing unauthorized access to AI models and operations.
  reference:
    - https://ollama.ai/
    - https://github.com/ollama/ollama
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-862
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"Ollama" port:11434
    fofa-query: body="Ollama" && port="11434"
  tags: ollama,exposure,misconfig,ai,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/tags"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "models", "modified_at", "digest", "size")'
        condition: and

    extractors:
      - type: json
        name: models
        part: body
        json:
          - '.models[].name'
# digest: 4a0a00473045022040c30eb2e46063cead5f6fe6ea2f100acdaeb2609c98503aa2792098dbea3367022100f67749eeec3e30001f2f96bf4b289f88c7717aaddf82abc00ee83a359935a908:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ollama-improper-authorization-ollama-improper-authorization.yaml`](../../pocs/2026/2026_ollama-improper-authorization-ollama-improper-authorization.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ollama-improper-authorization.yaml
- https://pentest-tools.com/vulnerabilities-exploits/ollama-improper-authorization_28593
- https://nsfocusglobal.com/ollama-unauthorized-access-vulnerability-due-to-misconfiguration-cnvd-2025-04094/
- https://www.tenable.com/plugins/was/114328
- https://systemweakness.com/ollama-exposed-unauthenticated-access-vulnerability-could-leak-your-llm-models-996798a1082f
- https://vuldb.com/vuln/337393
- https://cibersafety.com/en/vulnerability-cve-api-ollama-authentication-omission/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/ef8a38808ff27066d1404238348a88dfc74a3b2f
