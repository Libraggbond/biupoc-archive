---
title: 'invicti-enterprise-installer: Invicti Enterprise Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: invicti enterprise installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/invicti-enterprise-installer.yaml
biupoc_url: https://poc.biu.life/ti/y5j29iixPfhFnzc-wYp58SVfFpJgnDPFMRnxU45zHCU5X2KtDKJ-K_IuDhvRH5DfnYnf5MsTXEG5UD5H7Oztw5nFo9KVquJzu4-1ukyQPF8fo5uX-g
references:
- https://s4e.io/tools/invicti-enterprise-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/invicti-enterprise-installer.yaml
- https://docs.invicti.com/ie-is/install-on-premises-step-1
- https://www.invicti.com/web-application-vulnerabilities/unauthorized-access-to-a-web-app-installer
---

# invicti-enterprise-installer: Invicti Enterprise Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y5j29iixPfhFnzc-wYp58SVfFpJgnDPFMRnxU45zHCU5X2KtDKJ-K_IuDhvRH5DfnYnf5MsTXEG5UD5H7Oztw5nFo9KVquJzu4-1ukyQPF8fo5uX-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：invicti enterprise installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Invicti Enterprise Installation page.

## PoC

```yaml
id: invicti-enterprise-installer

info:
  name: Invicti Enterprise Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Invicti Enterprise Installation page.
  reference:
    - https://www.invicti.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Invicti Enterprise - Installation Wizard"
  tags: misconfig,install,exposure,invicti,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wizard/database/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Invicti Enterprise - Installation Wizard"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206dbb8b2c2ebe3f063eae301bdfb84c4cc01786c3b18093e0f9ff4500c1d5d25602210084cdf61108a96ec645451e42c037ba4eb8ad9684c831b03a1ef304001eed459a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_invicti-enterprise-installer-invicti-enterprise-installation-page-exposure.yaml`](../../pocs/2025/2025_invicti-enterprise-installer-invicti-enterprise-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/invicti-enterprise-installer.yaml
- https://s4e.io/tools/invicti-enterprise-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/invicti-enterprise-installer.yaml
- https://docs.invicti.com/ie-is/install-on-premises-step-1
- https://www.invicti.com/web-application-vulnerabilities/unauthorized-access-to-a-web-app-installer
