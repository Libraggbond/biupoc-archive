---
title: 'scrapyd-unauth: Scrapyd - Unauthenticated API Access'
cve: ''
severity: 高危
type: ''
vendor: scrapy
product: scrapyd
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/scrapyd-unauth.yaml
biupoc_url: https://poc.biu.life/ti/XzekgQ7EnEUt0OX6WgJle6CqMTmBIGZcrSyADkOtmumcFFbmZpqtRgLGmvkm6HmcENy2Xpe12FVCbzEzAMXpapOpIbA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/scrapyd-unauth.yaml
---

# scrapyd-unauth: Scrapyd - Unauthenticated API Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XzekgQ7EnEUt0OX6WgJle6CqMTmBIGZcrSyADkOtmumcFFbmZpqtRgLGmvkm6HmcENy2Xpe12FVCbzEzAMXpapOpIbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：scrapyd
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

Scrapyd, a service for deploying and running Scrapy spiders, only enables HTTP basic authentication when both the username and password options are set, and both are empty by default. An unauthenticated instance lets anyone list projects, spiders and jobs, read job logs, schedule or cancel crawls, and upload a new project version as a Python egg through addversion.json, which puts attacker-supplied code on the server that runs when one of its spiders is scheduled.

## PoC

```yaml
id: scrapyd-unauth

info:
  name: Scrapyd - Unauthenticated API Access
  author: franco944796
  severity: high
  description: |
    Scrapyd, a service for deploying and running Scrapy spiders, only enables HTTP basic authentication when both the username and password options are set, and both are empty by default. An unauthenticated instance lets anyone list projects, spiders and jobs, read job logs, schedule or cancel crawls, and upload a new project version as a Python egg through addversion.json, which puts attacker-supplied code on the server that runs when one of its spiders is scheduled.
  remediation: |
    Set username and password in scrapyd.conf (or SCRAPYD_USERNAME and SCRAPYD_PASSWORD), keep bind_address on a trusted interface, and restrict network access to the Scrapyd port.
  reference:
    - https://scrapyd.readthedocs.io/en/latest/config.html
    - https://scrapyd.readthedocs.io/en/latest/api.html
  classification:
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    vendor: scrapy
    product: scrapyd
    shodan-query: http.title:"Scrapyd"
    fofa-query: title="Scrapyd"
  tags: scrapyd,scrapy,exposure,misconfig,unauth

http:
  - raw:
      - |
        GET /daemonstatus.json HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "json")'
          - 'contains_all(body, "\"node_name\":", "\"pending\":", "\"running\":", "\"finished\":")'
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"node_name":\s*"([^"]+)"'
# digest: 490a0046304402202ed39ba3fb323e353a8f71bc2ed5e462ae532ef3b1f65ea65a14a6903b76615c02204d0675226146fa78d90859c7957df5ef73d41eb41d92703158346449d0f05e13:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_scrapyd-unauth-scrapyd-unauthenticated-api-access.yaml`](../../pocs/2026/2026_scrapyd-unauth-scrapyd-unauthenticated-api-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/scrapyd-unauth.yaml
