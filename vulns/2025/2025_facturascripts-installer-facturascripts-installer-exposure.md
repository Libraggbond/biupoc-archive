---
title: 'facturascripts-installer: FacturaScripts Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: facturascripts
product: facturascripts-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/facturascripts-installer.yaml
biupoc_url: https://poc.biu.life/ti/hTcxmfn1U2EfQmSk3nZc5USbUGDrNqet0MSL6101ifwyMCHb1kSmK4P8QWqz_ip24abC7COdkEGFzjWPLkef9MQD3jI
references:
- https://github.com/advisories/GHSA-vrxf-vrc4-22p7
- https://advisories.gitlab.com/composer/facturascripts/facturascripts/CVE-2026-42878/
- https://www.linkedin.com/posts/dailycve_facturascripts-installer-unauthenticated-activity-7458246419863339009-jEGh
- https://security.snyk.io/vuln/SNYK-PHP-FACTURASCRIPTSFACTURASCRIPTS-16624504
- https://github.com/NeoRazorX/facturascripts/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
---

# facturascripts-installer: FacturaScripts Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hTcxmfn1U2EfQmSk3nZc5USbUGDrNqet0MSL6101ifwyMCHb1kSmK4P8QWqz_ip24abC7COdkEGFzjWPLkef9MQD3jI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：facturascripts-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FacturaScripts is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: facturascripts-installer

info:
  name: FacturaScripts Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: FacturaScripts is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:facturascripts:facturascripts:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: facturascripts
    product: facturascripts
    shodan-query: html:"FacturaScripts installer"
  tags: misconfig,facturascripts,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'FacturaScripts installer'
          - 'connect to the database'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 490a00463044022023c9fd17da92444575b619bff2796db0d0b88eb616e2ae913ef223991ae9822302201f026ad2edee67508a1afeadff834f851d9e43dca10e5a7e6e2ca1f8bb33890e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_facturascripts-installer-facturascripts-installer-exposure.yaml`](../../pocs/2025/2025_facturascripts-installer-facturascripts-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/facturascripts-installer.yaml
- https://github.com/advisories/GHSA-vrxf-vrc4-22p7
- https://advisories.gitlab.com/composer/facturascripts/facturascripts/CVE-2026-42878/
- https://www.linkedin.com/posts/dailycve_facturascripts-installer-unauthenticated-activity-7458246419863339009-jEGh
- https://security.snyk.io/vuln/SNYK-PHP-FACTURASCRIPTSFACTURASCRIPTS-16624504
- https://github.com/NeoRazorX/facturascripts/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
