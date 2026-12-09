---
title: 'healthchecks-ui-exposure: Healthchecks UI Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: healthchecks ui
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/healthchecks-ui-exposure.yaml
biupoc_url: https://poc.biu.life/ti/J6RYjQ41dA_VxliC1Ivk42OaJ5HRChtxSArXs0OKxzfu-ealP6TgcRNA9rEyZ-sWdF0yMyVPMQMr9QLn
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/healthchecks-ui-exposure.yaml
- https://s4e.io/tools/healthchecks-ui-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
---

# healthchecks-ui-exposure: Healthchecks UI Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J6RYjQ41dA_VxliC1Ivk42OaJ5HRChtxSArXs0OKxzfu-ealP6TgcRNA9rEyZ-sWdF0yMyVPMQMr9QLn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：healthchecks ui
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Healthchecks UI is exposed.

## PoC

```yaml
id: healthchecks-ui-exposure

info:
  name: Healthchecks UI Exposure
  author: tess
  severity: low
  description: Healthchecks UI is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Health Checks UI"
  tags: misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 3

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Health Checks UI'
          - 'var webhookEndpoint'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022036a916f14162bfec23668f296ee9519200872ef72414977466813795ffcea9600220008bcc8e49bb2c635e7d25b5b1d22959907f458efb9211232e73c2bc30110ad1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_healthchecks-ui-exposure-healthchecks-ui-exposure.yaml`](../../pocs/2025/2025_healthchecks-ui-exposure-healthchecks-ui-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/healthchecks-ui-exposure.yaml
- https://s4e.io/tools/healthchecks-ui-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
