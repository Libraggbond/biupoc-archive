---
title: 'filestash-installer: Filestash - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: filestash
product: Filestash
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/filestash-installer.yaml
biupoc_url: https://poc.biu.life/ti/AdO4GfeS7HXJnYhgIqRvSWuoblchrpnWKR8dS4UPiZtwtnFxGylq8s6FcW1n0IGujO13tHLnSGKnPc_sbA
references:
- https://pentest-tools.com/vulnerabilities-exploits/filestash-installer-exposure_29235
- https://s4e.io/tools/filestash-installer-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24771167905
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24771169371
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-GXYLbxmi
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.3
- https://cve.imfht.com/poc_detail/711adf79374319b98e5807807653c74bfb7ecfbd
- https://t3rry1ng.com/blog/nuclei-poc-2026-04-23
---

# filestash-installer: Filestash - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AdO4GfeS7HXJnYhgIqRvSWuoblchrpnWKR8dS4UPiZtwtnFxGylq8s6FcW1n0IGujO13tHLnSGKnPc_sbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Filestash
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

FreeScout is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: filestash-installer

info:
  name: Filestash - Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    FreeScout is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:filestash:filestash:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: filestash
    product: filestash
    shodan-query: html:"Admin Console" html:"component-loader"
  tags: misconfig,exposure,install,filestash,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Admin Console</title>"
          - "component-loader"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220609d3c4c2505ad291632bc0b2c4eef7e59b9b4ae7b76b4489e1b108accaff6e6022100fc1973d81bda2204b1b3814b31da1b16e9ecfacc27721574c724c71d470d3e81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_filestash-installer-filestash-installer-exposure.yaml`](../../pocs/2026/2026_filestash-installer-filestash-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/filestash-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/filestash-installer-exposure_29235
- https://s4e.io/tools/filestash-installer-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24771167905
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24771169371
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-GXYLbxmi
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.3
- https://cve.imfht.com/poc_detail/711adf79374319b98e5807807653c74bfb7ecfbd
- https://t3rry1ng.com/blog/nuclei-poc-2026-04-23
