---
title: 'easy-viserlabs-installer: Easy Installer by ViserLab - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ViserLab Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/easy-viserlabs-installer.yaml
biupoc_url: https://poc.biu.life/ti/N9y_CvdRo3nHWvQtCqupMWGMu_lVjXqOhV75xpn31_PtZHx2nNOfflWnfqcfgVW331DXpAGyQT6NRQroKfK4jAHfgOt-v-RNqX6GyEQ
references:
- https://s4e.io/tools/easy-installer-by-viserlab-exposure-scanner
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://viserlab.com/
- https://gwmdp.dam.gov.bd/install/?action=requirements
---

# easy-viserlabs-installer: Easy Installer by ViserLab - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N9y_CvdRo3nHWvQtCqupMWGMu_lVjXqOhV75xpn31_PtZHx2nNOfflWnfqcfgVW331DXpAGyQT6NRQroKfK4jAHfgOt-v-RNqX6GyEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ViserLab Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a Easy Installer by ViserLab.

## PoC

```yaml
id: easy-viserlabs-installer

info:
  name: Easy Installer by ViserLab - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a Easy Installer by ViserLab.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Easy Installer by ViserLab"
  tags: install,easy,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Easy Installer by ViserLab</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d354cb40445416017d28acb4314d2f19b705823998b628e47d39998a0ad69d4c0221008a9ff48ca1fd8a7dc905ca19f382c7cca062de631b16c7093b784624cfb6053d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_easy-viserlabs-installer-easy-installer-by-viserlab-exposure.yaml`](../../pocs/2025/2025_easy-viserlabs-installer-easy-installer-by-viserlab-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/easy-viserlabs-installer.yaml
- https://s4e.io/tools/easy-installer-by-viserlab-exposure-scanner
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://viserlab.com/
- https://gwmdp.dam.gov.bd/install/?action=requirements
