---
title: 'ejbca-enterprise-installer: EJBCA Enterprise Cloud Configuration Wizard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: primekey
product: ejbca-enterprise-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ejbca-enterprise-installer.yaml
biupoc_url: https://poc.biu.life/ti/Oqg-K95k4sRxHnCNncpKSeB-Q5B0Oq_nBgCnt7C_jjw5-AuWUPXEnLSjEsxnt0GIsj6hQW6JWG7jGIaG_rCt-GBjYdXRurBGwvJmfya5_re5i3Xd1Ku-oXeHh829sgLIVlt6
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ejbca-enterprise-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://docs.keyfactor.com/ejbca-cloud/latest/configure-via-ejbca-cloud-configuration-wizard
- https://www.keyfactor.com/products/ejbca-enterprise-cloud/
- https://github.com/projectdiscovery/nuclei-templates
---

# ejbca-enterprise-installer: EJBCA Enterprise Cloud Configuration Wizard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Oqg-K95k4sRxHnCNncpKSeB-Q5B0Oq_nBgCnt7C_jjw5-AuWUPXEnLSjEsxnt0GIsj6hQW6JWG7jGIaG_rCt-GBjYdXRurBGwvJmfya5_re5i3Xd1Ku-oXeHh829sgLIVlt6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ejbca-enterprise-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed EJBCA Enterprise Cloud Installation page.

## PoC

```yaml
id: ejbca-enterprise-installer

info:
  name: EJBCA Enterprise Cloud Configuration Wizard - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed EJBCA Enterprise Cloud Installation page.
  reference:
    - https://aws.amazon.com/marketplace/pp/prodview-u2xdo5mkuilke
  classification:
    cpe: cpe:2.3:a:primekey:ejbca:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: primekey
    product: ejbca
    shodan-query: html:"EJBCA Enterprise Cloud Configuration Wizard"
  tags: misconfig,install,exposure,ejbca,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "EJBCA Enterprise Cloud Configuration Wizard"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100cbacdc58bfe3bf59bd794fff76bf87e3a884bdb63fde3e0fe519984965103816022100c5eb7aa04154ea49bf64aadf2a4d3dda40d51cb3db3ac261c9e538d0f3c067b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ejbca-enterprise-installer-ejbca-enterprise-cloud-configuration-wizard-exposure.yaml`](../../pocs/2025/2025_ejbca-enterprise-installer-ejbca-enterprise-cloud-configuration-wizard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ejbca-enterprise-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ejbca-enterprise-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://docs.keyfactor.com/ejbca-cloud/latest/configure-via-ejbca-cloud-configuration-wizard
- https://www.keyfactor.com/products/ejbca-enterprise-cloud/
- https://github.com/projectdiscovery/nuclei-templates
