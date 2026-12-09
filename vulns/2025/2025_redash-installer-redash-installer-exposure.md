---
title: 'redash-installer: Redash Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: redash
product: Redash Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/redash-installer.yaml
biupoc_url: https://poc.biu.life/ti/DD9cS2Tw0uVo_FOU0LJrJ94SFUegLWoDIV0vPvO-LSzqaxLcnMKJusCSjmHiRpCcSxWhPre0-0-z
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://ian.sh/redash
- https://nvd.nist.gov/vuln/detail/CVE-2021-41192
- https://pentest-tools.com/vulnerabilities-exploits/redash-setup-configuration-default-secrets-disclosure_2231
---

# redash-installer: Redash Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DD9cS2Tw0uVo_FOU0LJrJ94SFUegLWoDIV0vPvO-LSzqaxLcnMKJusCSjmHiRpCcSxWhPre0-0-z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Redash Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redash is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: redash-installer

info:
  name: Redash Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Redash is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:redash:redash:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: redash
    product: redash
    shodan-query: html:"Redash Initial Setup"
  tags: misconfig,redash,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Redash Initial Setup'
          - 'Admin User'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402200b54b23b87e70c764617443ba80143c5471581a63bde193b7cb192f8cdb76ae80220745e57ccc894a5281c25703cd524414adf7dda8e0aef772d45866ed42bc628d5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_redash-installer-redash-installer-exposure.yaml`](../../pocs/2025/2025_redash-installer-redash-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/redash-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://ian.sh/redash
- https://nvd.nist.gov/vuln/detail/CVE-2021-41192
- https://pentest-tools.com/vulnerabilities-exploits/redash-setup-configuration-default-secrets-disclosure_2231
