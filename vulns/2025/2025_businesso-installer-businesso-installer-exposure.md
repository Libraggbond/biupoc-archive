---
title: 'businesso-installer: Businesso Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Businesso Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/businesso-installer.yaml
biupoc_url: https://poc.biu.life/ti/MSUnc8BQBTswt5bstsdzRITunzMfT1gp3Ze3KO5MnfQUh5410zbsKYaDlFeEWG4tsULZ9l7X1BGwG0ZL
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/businesso-installer.yaml
- https://pureproducts.abacisoftware.com/
- https://nullcave.club/threads/businesso-business-website-saas-multitenancy-php.3625/
- https://codelist.cc/scripts3/260354-businesso-v60-multitenant-website-builder-saas-ai-powered-nulled.html
- https://codecanyon.net/item/businesso-business-website-builder-saas-multitenancy/34880110
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
---

# businesso-installer: Businesso Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MSUnc8BQBTswt5bstsdzRITunzMfT1gp3Ze3KO5MnfQUh5410zbsKYaDlFeEWG4tsULZ9l7X1BGwG0ZL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Businesso Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Businesso is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: businesso-installer

info:
  name: Businesso Installer Exposure
  author: ritikchaddha
  severity: high
  description: Businesso is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Businesso Installer"
    fofa-query: title="Businesso Installer"
  tags: misconfig,businesso,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/'

    host-redirects: true
    max-redirects: 2
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Businesso Installer</title>'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022019872f7b7baa6fd4a33d9c7b6590b61fbbd8932064e2b3dec3ea004f52954dbf0221009e3017754ee8d67397cb5638a49f12b3060485a86b64b53f487b2e1e685937e9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_businesso-installer-businesso-installer-exposure.yaml`](../../pocs/2025/2025_businesso-installer-businesso-installer-exposure.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/businesso-installer.yaml
- https://pureproducts.abacisoftware.com/
- https://nullcave.club/threads/businesso-business-website-saas-multitenancy-php.3625/
- https://codelist.cc/scripts3/260354-businesso-v60-multitenant-website-builder-saas-ai-powered-nulled.html
- https://codecanyon.net/item/businesso-business-website-builder-saas-multitenancy/34880110
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
