---
title: 'churchcrm-installer: ChurchCRM - Setup Exposure'
cve: ''
severity: 高危
type: ''
vendor: churchcrm
product: ChurchCRM
published: '2025-11-07'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/churchcrm-installer.yaml
biupoc_url: https://poc.biu.life/ti/pKUKHVKLEVMrFFS9OiL2WupWdgmTdfurgTGFeZ5AJdPjDKd-qZzLLoZFPU3o8q7IC1ULaQj1UPDk_Bpw3Da2R3olil4
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.2
- https://cve.imfht.com/poc_detail/ec1cc78eb08b781a082eb03025ab5e0d16920910
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/churchcrm-installer.yaml
- https://github.com/ChurchCRM/CRM/security/advisories/GHSA-m8jq-j3p9-2xf3
- https://nvd.nist.gov/vuln/detail/CVE-2025-62521
---

# churchcrm-installer: ChurchCRM - Setup Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pKUKHVKLEVMrFFS9OiL2WupWdgmTdfurgTGFeZ5AJdPjDKd-qZzLLoZFPU3o8q7IC1ULaQj1UPDk_Bpw3Da2R3olil4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ChurchCRM
- **收录日期**：2025-11-07
- **PoC 状态**：Public

## 描述

ChurchCRM setup is exposed.

## PoC

```yaml
id: churchcrm-installer

info:
  name: ChurchCRM - Setup Exposure
  author: Kazgangap
  severity: high
  description: |
    ChurchCRM setup is exposed.
  reference:
    - https://github.com/ChurchCRM/CRM
  metadata:
    vendor: churchcrm
    product: churchcrm
    shodan-query: http.title:"churchcrm"
    fofa-query: app="churchcrm"
  tags: misconfig,setup,churchcrm,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'contains(body, "ChurchCRM setup wizard")'
          - "status_code == 200"
        condition: and
# digest: 4a0a00473045022100d459f75d3237e42a6310578921a93def258fb96fe65755fcfc1b943a2425538402207370e3bb3f3d4e899ede265e5070876d3ba24c0e6dfc17501d7b9764dcad9153:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_churchcrm-installer-churchcrm-setup-exposure.yaml`](../../pocs/2025/2025_churchcrm-installer-churchcrm-setup-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/churchcrm-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.2
- https://cve.imfht.com/poc_detail/ec1cc78eb08b781a082eb03025ab5e0d16920910
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/churchcrm-installer.yaml
- https://github.com/ChurchCRM/CRM/security/advisories/GHSA-m8jq-j3p9-2xf3
- https://nvd.nist.gov/vuln/detail/CVE-2025-62521
