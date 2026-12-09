---
title: 'heimdall-dashboard-exposure: Heimdall Application Dashboard - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: linuxserver
product: Heimdall Application Dashboard
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/heimdall-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/iflJF5RG1OZq07d7xK4vRF4Q9_MP4RMGRcMzfM3l28tKg3Z49TjmvDc3CL4-yU1041CDeNP59KZCMGRMDdnGg-UfhHRFJ2epFdc7q7z-CS2y928VHDt5CIvmtzcChA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/heimdall-dashboard-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23746191172
- https://s4e.io/tools/heimdall-application-dashboard-unauthenticated-access-detection-scanner
- https://cve.imfht.com/poc_detail/1c3afc9760ccd221f123e8b972201932d0c7cbdf?lang=en
---

# heimdall-dashboard-exposure: Heimdall Application Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iflJF5RG1OZq07d7xK4vRF4Q9_MP4RMGRcMzfM3l28tKg3Z49TjmvDc3CL4-yU1041CDeNP59KZCMGRMDdnGg-UfhHRFJ2epFdc7q7z-CS2y928VHDt5CIvmtzcChA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Heimdall Application Dashboard
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Detected The Heimdall Application Dashboard was accessible without authentication.When it was deployed without the protection, the full dashboard-including all linked internal services and API credentials-was accessible to unauthenticated users.

## PoC

```yaml
id: heimdall-dashboard-exposure

info:
  name: Heimdall Application Dashboard - Unauthenticated Access
  author: 0x_Akoko
  severity: medium
  description: |
    Detected The Heimdall Application Dashboard was accessible without authentication.When it was deployed without the protection, the full dashboard-including all linked internal services and API credentials-was accessible to unauthenticated users.
  reference:
    - https://github.com/linuxserver/Heimdall
  metadata:
    verified: true
    max-request: 1
    product: heimdall
    shodan-query: 'http.title:"Heimdall"'
    fofa-query: 'title="Heimdall" || body="heimdall-logo-small.svg"'
  tags: heimdall,exposure,unauth,misconfig,dashboard

http:
  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}
        Accept: text/html

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(to_lower(body), "<title>heimdall</title>", "heimdall-logo-small.svg", "items/pintoggle", "id=\"pinlist\"")'
          - '!contains_any(to_lower(body), "password", "login")'
        condition: and
# digest: 4a0a004730450220776521dd64719abdfdd5ada0a6f991d94add080ff227a7864948199c71e374ae022100f51f1e617b04922858fcfd6c45d9a0dc5e8096eacd9613f2421fe01480213752:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_heimdall-dashboard-exposure-heimdall-application-dashboard-unauthenticated-access.yaml`](../../pocs/2026/2026_heimdall-dashboard-exposure-heimdall-application-dashboard-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/heimdall-dashboard-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23746191172
- https://s4e.io/tools/heimdall-application-dashboard-unauthenticated-access-detection-scanner
- https://cve.imfht.com/poc_detail/1c3afc9760ccd221f123e8b972201932d0c7cbdf?lang=en
