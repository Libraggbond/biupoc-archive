---
title: 'monstra-installer: Monstra Installation Exposure'
cve: ''
severity: 高危
type: ''
vendor: monstra
product: monstra-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/monstra-installer.yaml
biupoc_url: https://poc.biu.life/ti/vdowt12wWElzi994nVv_ELaYOjyKuNiW7hq2_hxb03c9MESKUzsgW_z-KtkYNVZTNsuiUjy-hfaf9mirfaE
references:
- https://www.scribd.com/document/750003702/nykaa
- https://simpleinfoseccom.wordpress.com/2018/05/27/monstra-cms-3-0-4-unauthenticated-user-credential-exposure/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.monstra.org/documentation/installation.html
- https://kashz.gitbook.io/kashz-jewels/services/monstra-cms
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/monstra-admin-panel.yaml
---

# monstra-installer: Monstra Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vdowt12wWElzi994nVv_ELaYOjyKuNiW7hq2_hxb03c9MESKUzsgW_z-KtkYNVZTNsuiUjy-hfaf9mirfaE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：monstra-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Monstra is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: monstra-installer

info:
  name: Monstra Installation Exposure
  author: ritikchaddha
  severity: high
  description: Monstra is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:monstra:monstra_cms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: monstra
    product: monstra_cms
    shodan-query: 'title:"Monstra :: Install"'
  tags: misconfig,monstra,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Monstra :: Install"

      - type: status
        status:
          - 200
# digest: 490a004630440220111c754070829f675ccf57c4977b247752a45cc57f53105d62639e945ead435a02203ae2b9b523ab396f344b6f95f1be33397c2fb46db90bb3e35bbe5c84985226cc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_monstra-installer-monstra-installation-exposure.yaml`](../../pocs/2025/2025_monstra-installer-monstra-installation-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/monstra-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://simpleinfoseccom.wordpress.com/2018/05/27/monstra-cms-3-0-4-unauthenticated-user-credential-exposure/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.monstra.org/documentation/installation.html
- https://kashz.gitbook.io/kashz-jewels/services/monstra-cms
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/monstra-admin-panel.yaml
