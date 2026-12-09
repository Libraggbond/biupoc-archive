---
title: 'oracle-ebs-credentials: Oracle E-Business System Credentials Page - Detect'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: oracle ebs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/oracle-ebs-credentials.yaml
biupoc_url: https://poc.biu.life/ti/yJ8RgFoC1Ep9sMqcjSA96VWw2U1dB6uUSSZ9rTmCtsZxO2bjqxWuTeoqFT7XqRd1Eoc-PxXna0Addf0oOpYwOzawBkzdfkHY-5m3mbh9vLdLtPnkWLXv
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/oracle-ebs-credentials.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/issues/8699
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/oracle-ebs-credentials-disclosure.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/oracle-ebs-credentials-disclosure.yaml
---

# oracle-ebs-credentials: Oracle E-Business System Credentials Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yJ8RgFoC1Ep9sMqcjSA96VWw2U1dB6uUSSZ9rTmCtsZxO2bjqxWuTeoqFT7XqRd1Eoc-PxXna0Addf0oOpYwOzawBkzdfkHY-5m3mbh9vLdLtPnkWLXv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：oracle ebs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Oracle E-Business System credentials page was detected.

## PoC

```yaml
id: oracle-ebs-credentials

info:
  name: Oracle E-Business System Credentials Page - Detect
  author: dhiyaneshDk
  severity: high
  description: Oracle E-Business System credentials page was detected.
  reference:
    - https://www.blackhat.com/docs/us-16/materials/us-16-Litchfield-Hackproofing-Oracle-eBusiness-Suite-wp-4.pdf
    - https://www.blackhat.com/docs/us-16/materials/us-16-Litchfield-Hackproofing-Oracle-eBusiness-Suite.pdf
    - http://www.davidlitchfield.com/AssessingOraclee-BusinessSuite11i.pdf
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,oracle,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/OA_HTML/jtfwrepo.xml'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "password="
          - "<PUSR_LIST>"
        part: body

      - type: word
        words:
          - "text/xml"
        part: header

      - type: status
        status:
          - 200
# digest: 4a0a004730450220668e9305a6f2a23bd3550d8b2b37256c4353177f791614d34cdddabd621d939f022100946c1186b6d2b4b8c7287b111541e3c178fa394d123d52689642742099142e29:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_oracle-ebs-credentials-oracle-e-business-system-credentials-page-detect.yaml`](../../pocs/2025/2025_oracle-ebs-credentials-oracle-e-business-system-credentials-page-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/oracle-ebs-credentials.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/issues/8699
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/oracle-ebs-credentials-disclosure.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/oracle-ebs-credentials-disclosure.yaml
