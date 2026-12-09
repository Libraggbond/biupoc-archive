---
title: 'fusionauth-admin-setup: FusionAuth Exposed Admin Setup'
cve: ''
severity: 高危
type: ''
vendor: fusionauth
product: fusionauth admin setup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fusionauth-admin-setup.yaml
biupoc_url: https://poc.biu.life/ti/-dSafRx8LnM9KtHqnI1J3WwlA6mo8Ety0MDB4XYJYFz2nF2vVQAnlezur_8QotbkQyzADHPBFgM5HQlrnVE1Yq1mm96s
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fusionauth-admin-setup.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://fusionauth.io/docs/get-started/download-and-install/setup
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/fusionauth-admin-panel.yaml
---

# fusionauth-admin-setup: FusionAuth Exposed Admin Setup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-dSafRx8LnM9KtHqnI1J3WwlA6mo8Ety0MDB4XYJYFz2nF2vVQAnlezur_8QotbkQyzADHPBFgM5HQlrnVE1Yq1mm96s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：fusionauth admin setup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FusionAuth Admin Setup is exposed.

## PoC

```yaml
id: fusionauth-admin-setup

info:
  name: FusionAuth Exposed Admin Setup
  author: ritikchaddha
  severity: high
  description: FusionAuth Admin Setup is exposed.
  classification:
    cpe: cpe:2.3:a:fusionauth:fusionauth:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: fusionauth
    product: fusionauth
    shodan-query: title:"FusionAuth Setup Wizard"
    fofa-query: title="FusionAuth Setup Wizard"
  tags: misconfig,fusionauth,admin,setup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/setup-wizard"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>FusionAuth Setup Wizard'
          - 'FusionAuth is now installed and running'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008bcc506c7b7ca393e7fdd7b29a6359b5ca3d95e2bf9017fded4169425d34d87b022100aa9bb1654a6c369776dd48e078c53a64023254c13962286fbe40463e777fe9d3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_fusionauth-admin-setup-fusionauth-exposed-admin-setup.yaml`](../../pocs/2025/2025_fusionauth-admin-setup-fusionauth-exposed-admin-setup.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fusionauth-admin-setup.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://fusionauth.io/docs/get-started/download-and-install/setup
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/fusionauth-admin-panel.yaml
