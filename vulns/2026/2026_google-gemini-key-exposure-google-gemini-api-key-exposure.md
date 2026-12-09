---
title: 'google-gemini-key-exposure: Google Gemini API Key - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Google Gemini
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/google/google-gemini-key-exposure.yaml
biupoc_url: https://poc.biu.life/ti/BOpHhbSax9XBEsOokc5FE7wSCePxivZKzcwCtKuMX3yV82pHrZpNy2rB_YMFXkiFmxgU4AgXEYK6d1MXKJZ8haPi3RETRr4s
references:
- https://trufflesecurity.com/blog/google-api-keys-werent-secrets-but-then-gemini-changed-the-rules
- https://www.malwarebytes.com/blog/news/2026/02/public-google-api-keys-can-be-used-to-expose-gemini-ai-data
- https://thehackernews.com/2026/02/thousands-of-public-google-cloud-api.html
- https://pentest-tools.com/vulnerabilities-exploits/google-gemini-api-key-exposure_29077
- https://www.cloudsek.com/blog/hardcoded-google-api-keys-in-top-android-apps-now-expose-gemini-ai
- https://zuplo.com/blog/google-api-key-gemini-vulnerability-lessons/
- https://www.securityweek.com/google-api-keys-in-android-apps-expose-gemini-endpoints-to-unauthorized-access/
- https://infosecwriteups.com/zero-infra-cloud-exploitation-hijacking-googles-gemini-via-public-api-keys-70959af91c7a
- https://equixly.com/blog/2026/04/02/how-gemini-turned-public-google-api-keys-into-secrets/
- https://www.lmgsecurity.com/google-gemini-changed-the-rules-are-your-api-keys-exposed/
---

# google-gemini-key-exposure: Google Gemini API Key - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BOpHhbSax9XBEsOokc5FE7wSCePxivZKzcwCtKuMX3yV82pHrZpNy2rB_YMFXkiFmxgU4AgXEYK6d1MXKJZ8haPi3RETRr4s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Google Gemini
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Detects exposed Google API keys and verifies access to the Gemini Files API endpoint. Exploitation can result in unauthorized data exposure, quota exhaustion, and potential financial loss.

## PoC

```yaml
id: google-gemini-key-exposure

info:
  name: Google Gemini API Key - Exposure
  author: Mestizo
  severity: high
  description: |
    Detects exposed Google API keys and verifies access to the Gemini Files API endpoint. Exploitation can result in unauthorized data exposure, quota exhaustion, and potential financial loss.
  metadata:
    max-request: 2
    verified: true
  tags: exposure,google,apikey,gemini

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        name: google_api_key
        part: body
        regex:
          - 'AIza[0-9A-Za-z\-_]{35}'
        internal: true

  - method: GET
    path:
      - "https://generativelanguage.googleapis.com/v1beta/files?key={{google_api_key}}"

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - '!contains(body, "error")'
          - '!status_code == 403'
        condition: and
# digest: 490a00463044022013e16f4f16e6b1ea7e1a61d64179ebdaa3eddfe6421eb9b46436e1c1014ee49902206d7a9a4846fc634386e0df9efa64b931d0e77828500de067d67560fc73601514:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_google-gemini-key-exposure-google-gemini-api-key-exposure.yaml`](../../pocs/2026/2026_google-gemini-key-exposure-google-gemini-api-key-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/google/google-gemini-key-exposure.yaml
- https://trufflesecurity.com/blog/google-api-keys-werent-secrets-but-then-gemini-changed-the-rules
- https://www.malwarebytes.com/blog/news/2026/02/public-google-api-keys-can-be-used-to-expose-gemini-ai-data
- https://thehackernews.com/2026/02/thousands-of-public-google-cloud-api.html
- https://pentest-tools.com/vulnerabilities-exploits/google-gemini-api-key-exposure_29077
- https://www.cloudsek.com/blog/hardcoded-google-api-keys-in-top-android-apps-now-expose-gemini-ai
- https://zuplo.com/blog/google-api-key-gemini-vulnerability-lessons/
- https://www.securityweek.com/google-api-keys-in-android-apps-expose-gemini-endpoints-to-unauthorized-access/
- https://infosecwriteups.com/zero-infra-cloud-exploitation-hijacking-googles-gemini-via-public-api-keys-70959af91c7a
- https://equixly.com/blog/2026/04/02/how-gemini-turned-public-google-api-keys-into-secrets/
- https://www.lmgsecurity.com/google-gemini-changed-the-rules-are-your-api-keys-exposed/
