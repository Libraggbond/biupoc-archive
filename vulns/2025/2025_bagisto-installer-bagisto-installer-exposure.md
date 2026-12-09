---
title: 'bagisto-installer: Bagisto Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: webkul
product: BagistoInstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/bagisto-installer.yaml
biupoc_url: https://poc.biu.life/ti/H0h5_y75YJD_zq12EUPAVDzf4p_7kZ46xnyVOoFjMipb-zNNooYsYn5dSmIh_v14giq6nwhfRUluEw
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.codeant.ai/vulnerability-database/cve-2026-21446
- https://bitninja.com/blog/enhancing-server-security-cve-2026-21446-alert/
- https://dev.to/cverports/cve-2026-21446-bagistos-open-house-how-an-ajax-header-stole-the-admin-panel-1bml
- https://www.cve.org/CVERecord?id=CVE-2026-21446
- https://nvd.nist.gov/vuln/detail/CVE-2026-21447
- https://www.sentinelone.com/vulnerability-database/cve-2026-21446/
---

# bagisto-installer: Bagisto Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H0h5_y75YJD_zq12EUPAVDzf4p_7kZ46xnyVOoFjMipb-zNNooYsYn5dSmIh_v14giq6nwhfRUluEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：BagistoInstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bagisto is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: bagisto-installer

info:
  name: Bagisto Installer Exposure
  author: ritikchaddha
  severity: high
  description: Bagisto is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:webkul:bagisto:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: webkul
    product: bagisto
    shodan-query: http.title:"Bagisto Installer"
  tags: misconfig,bagisto,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installer'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Bagisto Installer'

      - type: status
        status:
          - 200
# digest: 490a00463044022057aa406c0085a6aa86fbe3adc2d619e2420539ec02c1910fb206b0c9ce461d190220786aad2dd19d9d07821ff826a15a50e7fd37952c80031d81c13eaade293c121f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bagisto-installer-bagisto-installer-exposure.yaml`](../../pocs/2025/2025_bagisto-installer-bagisto-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/bagisto-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.codeant.ai/vulnerability-database/cve-2026-21446
- https://bitninja.com/blog/enhancing-server-security-cve-2026-21446-alert/
- https://dev.to/cverports/cve-2026-21446-bagistos-open-house-how-an-ajax-header-stole-the-admin-panel-1bml
- https://www.cve.org/CVERecord?id=CVE-2026-21446
- https://nvd.nist.gov/vuln/detail/CVE-2026-21447
- https://www.sentinelone.com/vulnerability-database/cve-2026-21446/
