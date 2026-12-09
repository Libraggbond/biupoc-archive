---
title: 'salesforce-credentials: Salesforce Credentials - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: salesforce credentials
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/salesforce-credentials.yaml
biupoc_url: https://poc.biu.life/ti/c7w5XhUZU0BrZ6Jl4edk8FDFQhhUuRI9to39iW15nQOKTY585esbZODKkKoXVtWQzIIEDIySH6XnjiqKcFfP
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/salesforce-credentials.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
---

# salesforce-credentials: Salesforce Credentials - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c7w5XhUZU0BrZ6Jl4edk8FDFQhhUuRI9to39iW15nQOKTY585esbZODKkKoXVtWQzIIEDIySH6XnjiqKcFfP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：salesforce credentials
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Salesforce credentials information was detected.

## PoC

```yaml
id: salesforce-credentials

info:
  name: Salesforce Credentials - Detect
  author: geeknik
  severity: high
  description: Salesforce credentials information was detected.
  reference:
    - https://github.com/daveagp/websheets
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: exposure,files,salesforce,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/js/salesforce.js'
      - '{{BaseURL}}/salesforce.js'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'jsforce.Connection'
          - 'conn.login'
          - 'conn.query'
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008e94b778977264189ce9826843d30bcf2d9004fd9b64f76f93ed132cbaed2963022024bcb9ef80bbd11cdfa085ec170560a0d2fe7866381db78a46579303ed313348:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_salesforce-credentials-salesforce-credentials-detect.yaml`](../../pocs/2025/2025_salesforce-credentials-salesforce-credentials-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/salesforce-credentials.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
