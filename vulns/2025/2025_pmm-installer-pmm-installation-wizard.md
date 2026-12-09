---
title: 'pmm-installer: PMM Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: percona
product: pmm-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pmm-installer.yaml
biupoc_url: https://poc.biu.life/ti/7FEyk8JK2jFvk9tu8NfbUCwhLXspFk1VD2BTfJjPa8GNR5SUTVfqE1Cg6NzBVAs3NFuLReKDBIiP
references:
- https://docs.percona.com/percona-monitoring-and-management/3/install-pmm/index.html
- https://github.com/percona/pmm
- https://s4e.io/tools/pmm-installation-page-exposure-scanner
- https://pentest-tools.com/vulnerabilities-exploits/pmm-installation-wizard_25212
- https://docs.percona.com/percona-monitoring-and-management/3/quickstart/quickstart.html
- https://github.com/percona/pmm/releases
- https://install.salesforce.org/products/program-management
- https://percona.community/blog/2023/01/16/setting-up-pmm-for-monitoring-your-databases-on-windows/
---

# pmm-installer: PMM Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7FEyk8JK2jFvk9tu8NfbUCwhLXspFk1VD2BTfJjPa8GNR5SUTVfqE1Cg6NzBVAs3NFuLReKDBIiP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：pmm-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PMM is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: pmm-installer

info:
  name: PMM Installation Wizard
  author: pussycat0x
  severity: high
  description: PMM is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:percona:monitoring_and_management:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: percona
    product: monitoring_and_management
    shodan-query: http.title:"PMM Installation Wizard"
  tags: misconfig,exposure,install,pmm,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/password-page/ovf/account-credentials-ovf"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "PMM Installation Wizard"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220140e7aec3fe41041084b94a32b92aaac6ad23dc65616e8521cf8e87529fa882902210091ae836b2623ca4a71843f2847ae486b893aa09a909cf01d00c2e71363e5f9b1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pmm-installer-pmm-installation-wizard.yaml`](../../pocs/2025/2025_pmm-installer-pmm-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pmm-installer.yaml
- https://docs.percona.com/percona-monitoring-and-management/3/install-pmm/index.html
- https://github.com/percona/pmm
- https://s4e.io/tools/pmm-installation-page-exposure-scanner
- https://pentest-tools.com/vulnerabilities-exploits/pmm-installation-wizard_25212
- https://docs.percona.com/percona-monitoring-and-management/3/quickstart/quickstart.html
- https://github.com/percona/pmm/releases
- https://install.salesforce.org/products/program-management
- https://percona.community/blog/2023/01/16/setting-up-pmm-for-monitoring-your-databases-on-windows/
