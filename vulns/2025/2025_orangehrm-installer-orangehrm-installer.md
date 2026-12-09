---
title: 'orangehrm-installer: OrangeHrm Installer'
cve: ''
severity: 高危
type: ''
vendor: orangehrm
product: OrangeHrm Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/orangehrm-installer.yaml
biupoc_url: https://poc.biu.life/ti/tJxgj8qGVFqUWMecf4cPf7mse9IwTNSjR_Waj39HqZtmZxcw2bPvJzi2pcfMcyYcKb_Ap5Ur
references:
- https://github.com/orangehrm/orangehrm
- https://github.com/orangehrm/orangehrm/wiki/Installation-Guide-(Web)
- https://starterhelp.orangehrm.com/hc/en-us/articles/5295915003666-OrangeHRM-Starter-Installation-Guide
- https://sourceforge.net/projects/orangehrm/
- https://hub.docker.com/r/orangehrm/orangehrm
- https://orangehrm.com/assets/Files/OrangeHRMWebInstallationGuideforWindows.pdf
- https://starterhelp.orangehrm.com/hc/en-us/articles/12109282607388-Installing-OrangeHRM-Starter
- https://mariushosting.com/how-to-install-orangehrm-on-your-synology-nas/
- https://installatron.com/orangehrm/install
- https://kb.hosting.com/docs/orangehrm
---

# orangehrm-installer: OrangeHrm Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tJxgj8qGVFqUWMecf4cPf7mse9IwTNSjR_Waj39HqZtmZxcw2bPvJzi2pcfMcyYcKb_Ap5Ur) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：OrangeHrm Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OrangeHrm is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: orangehrm-installer

info:
  name: OrangeHrm Installer
  author: pussycat0x
  severity: high
  description: OrangeHrm is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:orangehrm:orangehrm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: orangehrm
    product: orangehrm
    shodan-query: http.title:"OrangeHRM Web Installation Wizard"
  tags: misconfig,exposure,install,orangehrm,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/installer/installerUI.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "OrangeHRM Web Installation Wizard"
          - "admin user creation"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009d9157e71205712f8e0050be82b230b2d57edf16d4e4a09a98858f145f4a3ca4022100e3884cd704cdffdd3dd9de087a1c09f66ed16dc5cd3a7b5f20af349a661c96b1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_orangehrm-installer-orangehrm-installer.yaml`](../../pocs/2025/2025_orangehrm-installer-orangehrm-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/orangehrm-installer.yaml
- https://github.com/orangehrm/orangehrm
- https://github.com/orangehrm/orangehrm/wiki/Installation-Guide-(Web)
- https://starterhelp.orangehrm.com/hc/en-us/articles/5295915003666-OrangeHRM-Starter-Installation-Guide
- https://sourceforge.net/projects/orangehrm/
- https://hub.docker.com/r/orangehrm/orangehrm
- https://orangehrm.com/assets/Files/OrangeHRMWebInstallationGuideforWindows.pdf
- https://starterhelp.orangehrm.com/hc/en-us/articles/12109282607388-Installing-OrangeHRM-Starter
- https://mariushosting.com/how-to-install-orangehrm-on-your-synology-nas/
- https://installatron.com/orangehrm/install
- https://kb.hosting.com/docs/orangehrm
