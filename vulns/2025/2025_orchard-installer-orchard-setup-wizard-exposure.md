---
title: 'orchard-installer: Orchard Setup Wizard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: orchardproject
product: orchard-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/orchard-installer.yaml
biupoc_url: https://poc.biu.life/ti/MQaH1zoTIT8P6DH60LZNOcgEBUkuq5Sdg9ebbnRXv_9rJjVLxcplB3Smtd-SL4RCyue74yHwUhFnXk1pjrhFRupziA
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/orchard-installer.yaml
---

# orchard-installer: Orchard Setup Wizard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MQaH1zoTIT8P6DH60LZNOcgEBUkuq5Sdg9ebbnRXv_9rJjVLxcplB3Smtd-SL4RCyue74yHwUhFnXk1pjrhFRupziA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：orchard-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Orchard is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: orchard-installer

info:
  name: Orchard Setup Wizard - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Orchard is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:orchardproject:orchard:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: orchardproject
    product: orchard
    shodan-query: html:"Orchard Setup - Get Started"
  tags: misconfig,exposure,install,orchard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Orchard Setup - Get Started"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220240ed86ea02f3138413c9e5526fd7cf90ee24838691d461d6d6bfab9bd75382402210087d71d6a8aea18af697a5e9e88771981f52b98c708f28b982ce3c88eece2a2e4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_orchard-installer-orchard-setup-wizard-exposure.yaml`](../../pocs/2025/2025_orchard-installer-orchard-setup-wizard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/orchard-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/orchard-installer.yaml
