---
title: 'modx-installer: ModX CMS - Unfinished Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ModX CMS
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/modx-installer.yaml
biupoc_url: https://poc.biu.life/ti/CLwZONPDZHIn6n4JRPYUvn2gSIRlm7l2Or4bpSqaBOeRFroyUd-i6YZ9mPYjatSe1NFSH71OcVwy7Fb4N5zRA7hM4ptqCg
references:
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23823383202
- https://github.com/projectdiscovery/nuclei-templates/pull/15757
- https://github.com/projectdiscovery/nuclei-templates/tree/modx-installer
- https://cve.imfht.com/poc_detail/8cda6b63bd6c6c511d5285b3047c234b08efef59
- https://s4e.io/tools/modx-cms-unfinished-installation-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23823331407
- https://docs.modx.com/3.x/en/getting-started/installation/standard
- https://bobsguides.com/installing-modx.html
---

# modx-installer: ModX CMS - Unfinished Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CLwZONPDZHIn6n4JRPYUvn2gSIRlm7l2Or4bpSqaBOeRFroyUd-i6YZ9mPYjatSe1NFSH71OcVwy7Fb4N5zRA7hM4ptqCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ModX CMS
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Detected accessible ModX CMS installation or setup pages that indicated an incomplete installation.An exposed installation interface allowed attackers to complete the setup process and gain administrative access.

## PoC

```yaml
id: modx-installer

info:
  name: ModX CMS - Unfinished Installation
  author: DhiyaneshDk
  severity: high
  description: |
    Detected accessible ModX CMS installation or setup pages that indicated an incomplete installation.An exposed installation interface allowed attackers to complete the setup process and gain administrative access.
  reference:
    - https://modx.com/
    - https://docs.modx.com/3.x/en/getting-started/installation
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"MODX Revolution"
  tags: modx,install,exposure,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "ModX Revolution"
          - "installer-steps"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 490a004630440220362773cfb1ce90066eb82f6a002f0f7faf34028035842df6d7bfc79840a0108c0220561a2549b3c6f5ba6ad3e96fa0680ec8ef32cc20e7540bc84d3764c4c971551a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_modx-installer-modx-cms-unfinished-installation.yaml`](../../pocs/2026/2026_modx-installer-modx-cms-unfinished-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/modx-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23823383202
- https://github.com/projectdiscovery/nuclei-templates/pull/15757
- https://github.com/projectdiscovery/nuclei-templates/tree/modx-installer
- https://cve.imfht.com/poc_detail/8cda6b63bd6c6c511d5285b3047c234b08efef59
- https://s4e.io/tools/modx-cms-unfinished-installation-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23823331407
- https://docs.modx.com/3.x/en/getting-started/installation/standard
- https://bobsguides.com/installing-modx.html
