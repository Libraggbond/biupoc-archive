---
title: 'unauth-mulesoft-dataweave: MuleSoft DataWeave Interactive Learning Environment - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MuleSoft DataWeave
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-mulesoft-dataweave.yaml
biupoc_url: https://poc.biu.life/ti/vg4JSJFWKl8x9IGr9zZUvUNP2PWp4njYj-njMrBCgQZFj3C2rCItXYsjmGsTY48tQzwaYSq2q3PkfUp_lT69QOaw_40k1Qg0_ss5OCBiyI8Sxt2rzVLUliAAAPfVg3bdenQxM0CcU7ILQIc7t8m_9Q
references: []
---

# unauth-mulesoft-dataweave: MuleSoft DataWeave Interactive Learning Environment - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vg4JSJFWKl8x9IGr9zZUvUNP2PWp4njYj-njMrBCgQZFj3C2rCItXYsjmGsTY48tQzwaYSq2q3PkfUp_lT69QOaw_40k1Qg0_ss5OCBiyI8Sxt2rzVLUliAAAPfVg3bdenQxM0CcU7ILQIc7t8m_9Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MuleSoft DataWeave
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

The MuleSoft DataWeave Interactive Learning Environment is publicly accessible without authentication

## PoC

```yaml
id: unauth-mulesoft-dataweave

info:
  name: MuleSoft DataWeave Interactive Learning Environment - Unauthenticated Access
  author: Th3l0newolf
  severity: high
  description: |
    The MuleSoft DataWeave Interactive Learning Environment is publicly accessible without authentication
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cwe-id: CWE-94
  metadata:
    max-request: 1
    verified: true
    shodan-query: html:"DataWeave Interactive Learning Environment"
  tags: panel,mulesoft,dataweave,rce,critical,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "DataWeave Interactive Learning Environment")'
          - 'contains_all(body, "dw-monaco-version", "MuleSoft Developers")'
          - 'contains(header, "data-weave")'
        condition: and
# digest: 4a0a00473045022100fc6f990ceb78fd4fdd9e6eee6bdc45e31f80c1034782188c43d35b786d7aece2022040c6777cc18f8ba611080a4782f34cab721a884fbe35b5601298b976b764255b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_unauth-mulesoft-dataweave-mulesoft-dataweave-interactive-learning-environment-unauthentica.yaml`](../../pocs/2026/2026_unauth-mulesoft-dataweave-mulesoft-dataweave-interactive-learning-environment-unauthentica.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-mulesoft-dataweave.yaml
- 无
