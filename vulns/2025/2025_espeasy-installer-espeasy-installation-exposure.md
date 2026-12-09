---
title: 'espeasy-installer: ESPEasy Installation Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: espeasy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/espeasy-installer.yaml
biupoc_url: https://poc.biu.life/ti/_TJwKqYlPBL0VPR-22Xn7jiTgwmtWZdjxkYEIhvSZoGBKTWw8mjEmkFS6CWFXK6iSthPZzDvg3rt3EE0IqIbzR4M
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/espeasy-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://td-er.nl/ESPEasy/
- https://github.com/letscontrolit/ESPEasy
---

# espeasy-installer: ESPEasy Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_TJwKqYlPBL0VPR-22Xn7jiTgwmtWZdjxkYEIhvSZoGBKTWw8mjEmkFS6CWFXK6iSthPZzDvg3rt3EE0IqIbzR4M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：espeasy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ESPEasy is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: espeasy-installer

info:
  name: ESPEasy Installation Exposure
  author: ritikchaddha
  severity: medium
  description: ESPEasy is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,espeasy,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ESPEasy"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Install ESPEasy"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f098271167425ada3b991c6fff31533d06b91fd1cf2d794f49b13f99534eabc502205ce98a92e1640a7b73ffdf597bab9873c0483e7c4274692f829abe9d07e9b059:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_espeasy-installer-espeasy-installation-exposure.yaml`](../../pocs/2025/2025_espeasy-installer-espeasy-installation-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/espeasy-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://td-er.nl/ESPEasy/
- https://github.com/letscontrolit/ESPEasy
