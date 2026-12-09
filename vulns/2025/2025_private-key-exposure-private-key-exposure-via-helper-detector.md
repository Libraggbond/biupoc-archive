---
title: 'private-key-exposure: Private key exposure via helper detector'
cve: ''
severity: 高危
type: ''
vendor: ''
product: helper detector
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/private-key-exposure.yaml
biupoc_url: https://poc.biu.life/ti/e25sfIRESKYC1Qec676p_bOubmGjSXN97y6nzehxkYQ8j1vqzQTdUAApSkHjPaH3prxyopOixSVbG5OX_Lm5E-OEp3eG70vhLFw
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/private_key_exposure/
- https://www.scribd.com/document/750003702/nykaa
- https://docs.escape.tech/documentation/platform/vulnerabilities/awstats_config_exposure/
- https://docs.escape.tech/documentation/reference/vulnerabilities/leaking_authentication/
---

# private-key-exposure: Private key exposure via helper detector

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e25sfIRESKYC1Qec676p_bOubmGjSXN97y6nzehxkYQ8j1vqzQTdUAApSkHjPaH3prxyopOixSVbG5OX_Lm5E-OEp3eG70vhLFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：helper detector
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for private key exposure by attempting to query the helper endpoint on node_modules

## PoC

```yaml
id: private-key-exposure

info:
  name: Private key exposure via helper detector
  author: aashiq
  severity: high
  description: Searches for private key exposure by attempting to query the helper endpoint on node_modules
  metadata:
    max-request: 1
  tags: exposure,node,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/node_modules/mqtt/test/helpers/"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - "Index of /node_modules/mqtt/test/helpers"
          - "Parent Directory"
        condition: and
# digest: 4b0a004830460221009507772f12bfed388757f3491783822e5b28fc08b4470d13cf57c130cd92ec62022100f12ccd0ae0e56674c05f2d8b8a17727ab2046e53475357ed214cf2be2cab10f6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_private-key-exposure-private-key-exposure-via-helper-detector.yaml`](../../pocs/2025/2025_private-key-exposure-private-key-exposure-via-helper-detector.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/private-key-exposure.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/private_key_exposure/
- https://www.scribd.com/document/750003702/nykaa
- https://docs.escape.tech/documentation/platform/vulnerabilities/awstats_config_exposure/
- https://docs.escape.tech/documentation/reference/vulnerabilities/leaking_authentication/
