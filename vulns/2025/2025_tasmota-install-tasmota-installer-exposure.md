---
title: 'tasmota-install: Tasmota Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: tasmota_project
product: Tasmota Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tasmota-install.yaml
biupoc_url: https://poc.biu.life/ti/IiUAiOk1YWr6Cpx9reVzz7ElvDDMCoqW54MR86GLC97qANz01yNwjg8JpgMpa6e8gm3GBeLpGHo32A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tasmota-install.yaml
- https://tasmota.github.io/install/
- https://github.com/tasmota/install
- https://tasmota.github.io/docs/Getting-Started/
- https://github.com/arendst/Tasmota
---

# tasmota-install: Tasmota Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IiUAiOk1YWr6Cpx9reVzz7ElvDDMCoqW54MR86GLC97qANz01yNwjg8JpgMpa6e8gm3GBeLpGHo32A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Tasmota Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tasmota is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: tasmota-install

info:
  name: Tasmota Installer Exposure
  author: ritikchaddha
  severity: high
  description: Tasmota is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:o:tasmota_project:tasmota:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: tasmota_project
    product: tasmota
    shodan-query: title:"Tasmota"
  tags: misconfig,tasmota,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Install Tasmota"
          - "Tasmota Installer"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502201ac26403ad8d68bc051e8adc425fb1431042ca76c5ae114f4316a054edadb068022100ed5fcf2ebb7d1c20026f878077b21119527cd1ea96baa45cf7e587464a2da997:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tasmota-install-tasmota-installer-exposure.yaml`](../../pocs/2025/2025_tasmota-install-tasmota-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tasmota-install.yaml
- https://tasmota.github.io/install/
- https://github.com/tasmota/install
- https://tasmota.github.io/docs/Getting-Started/
- https://github.com/arendst/Tasmota
