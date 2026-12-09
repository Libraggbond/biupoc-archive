---
title: 'remita-credentials: Remita Merchant ID & API Key - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Remita Credentials
published: '2026-03-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/remita/remita-credentials.yaml
biupoc_url: https://poc.biu.life/ti/s0ziQrE0NhnBVl-G9K8YhDrgqSu9d1P0hzDr6s7RJzucDNop7hy9_FvLh9Kpw8YqlthLq_iyOHs41ctGz69H7GjOWSe70wyHPmrHEn9tnQw
references:
- https://s4e.io/tools/remita-merchant-id-api-key-exposure-detection-scanner
- https://gazettengr.com/remita-begins-api-key-resets-amid-alleged-hack-exposing-kyc-data-of-nigerians/
- https://orientalnewsng.com/remita-says-payment-infrastructure-highly-secured-urges-banking-partners-to-regenerate-api-credentials/
- https://www.linkedin.com/posts/naijaonpoint_remita-begins-api-key-resets-amid-alleged-activity-7447157477391065088-9mos
- https://api.remita.net/
---

# remita-credentials: Remita Merchant ID & API Key - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s0ziQrE0NhnBVl-G9K8YhDrgqSu9d1P0hzDr6s7RJzucDNop7hy9_FvLh9Kpw8YqlthLq_iyOHs41ctGz69H7GjOWSe70wyHPmrHEn9tnQw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Remita Credentials
- **收录日期**：2026-03-02
- **PoC 状态**：Public

## 描述

Detected exposed Remita merchant IDs, API keys, and secret hashes in application source code, configuration files, or publicly accessible assets.

## PoC

```yaml
id: remita-credentials

info:
  name: Remita Merchant ID & API Key - Exposure
  author: Lloydcoder
  severity: low
  description: |
    Detected exposed Remita merchant IDs, API keys, and secret hashes in application source code, configuration files, or publicly accessible assets.
  reference:
    - https://api.remita.net/
  tags: exposure,remita,fintech,tinlance,lloydcoder,token

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - "merchantId[\"']?\\s*[:=]\\s*[\"']?\\d{10,}[\"']?"

      - type: word
        words:
          - "remita"
          - "merchantId"
          - "publicKey"
        condition: or
        case-insensitive: true
# digest: 4b0a004830460221009ce4eac9cf5f509753f5f6292a384e5b9fc6f2004e1fa5104b3af559ad3d7f54022100dd953986a7f7384c8a577c21941116d131b3e6d86e488f7c357cc7f04d497601:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_remita-credentials-remita-merchant-id-api-key-exposure.yaml`](../../pocs/2026/2026_remita-credentials-remita-merchant-id-api-key-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/remita/remita-credentials.yaml
- https://s4e.io/tools/remita-merchant-id-api-key-exposure-detection-scanner
- https://gazettengr.com/remita-begins-api-key-resets-amid-alleged-hack-exposing-kyc-data-of-nigerians/
- https://orientalnewsng.com/remita-says-payment-infrastructure-highly-secured-urges-banking-partners-to-regenerate-api-credentials/
- https://www.linkedin.com/posts/naijaonpoint_remita-begins-api-key-resets-amid-alleged-activity-7447157477391065088-9mos
- https://api.remita.net/
