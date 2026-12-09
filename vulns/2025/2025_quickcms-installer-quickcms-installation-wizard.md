---
title: 'quickcms-installer: QuickCMS Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: ''
product: QuickCMS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/quickcms-installer.yaml
biupoc_url: https://poc.biu.life/ti/Vnex-pGXuuGuBXmTmNlamwl9IJcjbKKw-Mg0s6CWNJIdsNrrs2pRcnemXIIXmQZ9XJYqHLfTDcYt1JBQEfCU8tM
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
- https://github.com/projectdiscovery/nuclei-templates
- https://opensolution.org/docs/?p=en-install
- https://wiki.crowncloud.net/?How_to_Install_Quick_CMS_with_Apache_on_AlmaLinux_8
- https://www.linuxhelp.com/how-to-install-quick-cms-on-ubuntu-20-4-1
- https://github.com/dhiyaneshdk
---

# quickcms-installer: QuickCMS Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vnex-pGXuuGuBXmTmNlamwl9IJcjbKKw-Mg0s6CWNJIdsNrrs2pRcnemXIIXmQZ9XJYqHLfTDcYt1JBQEfCU8tM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：QuickCMS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PMM is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: quickcms-installer

info:
  name: QuickCMS Installation Wizard
  author: DhiyaneshDK
  severity: high
  description: |
    PMM is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"QuickCMS Installation"
  tags: misconfig,exposure,install,quickcms,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "QuickCMS Installation"

      - type: status
        status:
          - 200
# digest: 490a004630440220157da463e3ce1ee96ce738f0ed8fe86726f9d4a065e3c6b1bdd075a7f2a1118e0220496a27972548b38d0671abd9eb53a96039675af745ee27f7a82cbaf118dda843:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_quickcms-installer-quickcms-installation-wizard.yaml`](../../pocs/2025/2025_quickcms-installer-quickcms-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/quickcms-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
- https://github.com/projectdiscovery/nuclei-templates
- https://opensolution.org/docs/?p=en-install
- https://wiki.crowncloud.net/?How_to_Install_Quick_CMS_with_Apache_on_AlmaLinux_8
- https://www.linuxhelp.com/how-to-install-quick-cms-on-ubuntu-20-4-1
- https://github.com/dhiyaneshdk
