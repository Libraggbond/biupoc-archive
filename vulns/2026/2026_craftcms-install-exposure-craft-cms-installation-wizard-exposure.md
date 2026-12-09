---
title: 'craftcms-install-exposure: Craft CMS Installation Wizard Exposure'
cve: ''
severity: 高危
type: ''
vendor: craftcms
product: Craft CMS
published: '2026-02-03'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/craftcms-install-exposure.yaml
biupoc_url: https://poc.biu.life/ti/8LXtQgHlZwTjpWvRBoaLSvXSNv0e0ADL3CD2jRove1RhJFSGESrlRtQjJhQ5-qPBjelIdnZKPVjPX0GGKjDhpN5UYSMCTUACiRx5Yxs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/craftcms-install-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://craftcms.com/docs/5.x/install.html
- https://craftcms.com/knowledge-base/first-time-setup
---

# craftcms-install-exposure: Craft CMS Installation Wizard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8LXtQgHlZwTjpWvRBoaLSvXSNv0e0ADL3CD2jRove1RhJFSGESrlRtQjJhQ5-qPBjelIdnZKPVjPX0GGKjDhpN5UYSMCTUACiRx5Yxs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Craft CMS
- **收录日期**：2026-02-03
- **PoC 状态**：Public

## 描述

Detected Craft CMS installation wizard was exposed, allowing attackers to complete the installation process and gain administrative access to the CMS.

## PoC

```yaml
id: craftcms-install-exposure

info:
  name: Craft CMS Installation Wizard Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected Craft CMS installation wizard was exposed, allowing attackers to complete the installation process and gain administrative access to the CMS.
  reference:
    - https://craftcms.com/docs/4.x/installation.html
    - https://craftcms.com/knowledge-base/securing-craft
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N
    cvss-score: 9.1
    cwe-id: CWE-284
  metadata:
    max-request: 1
    shodan-query: http.html:"Craft CMS"
    fofa-query: body="Craft CMS"
  tags: craftcms,install,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/install"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Install Craft", "Create your account", "/cpresources/")'
          - 'contains(header, "CRAFT_CSRF_TOKEN")'
        condition: and
# digest: 490a00463044022016afd102fc52cd6bb90060d6c32e511b7643ddcf11eaa9e2a1b47cfd4f4960d5022057b1df7fc257fe29af04ba540138055ff4f60440632b7c4a279fa1cf07b6084b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_craftcms-install-exposure-craft-cms-installation-wizard-exposure.yaml`](../../pocs/2026/2026_craftcms-install-exposure-craft-cms-installation-wizard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/craftcms-install-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://craftcms.com/docs/5.x/install.html
- https://craftcms.com/knowledge-base/first-time-setup
