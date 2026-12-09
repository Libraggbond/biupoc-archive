---
title: 'webasyst-installer: Webasyst Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: webasyst installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webasyst-installer.yaml
biupoc_url: https://poc.biu.life/ti/UkI9NbCB1741f6hjxcy91uy4mKEzrt2lr7Girki9rOLHw3t-z2ZcMHDSDgmY3P22zf6Js1s9x5Xea3U
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webasyst-installer.yaml
---

# webasyst-installer: Webasyst Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UkI9NbCB1741f6hjxcy91uy4mKEzrt2lr7Girki9rOLHw3t-z2ZcMHDSDgmY3P22zf6Js1s9x5Xea3U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：webasyst installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Webasyst is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: webasyst-installer

info:
  name: Webasyst Installer Exposure
  author: ritikchaddha
  severity: high
  description: Webasyst is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"Webasyst Installer"
  tags: misconfig,webasyst,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Webasyst Installer'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204104ceb19e998055bbd3153fe177530f040c637fae3e051080ee0d12a1f64261022100d93f62ad8de040af8e9e4e9cf491cca93e0317106cab0f57d13b9c78c4a9405b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_webasyst-installer-webasyst-installer-exposure.yaml`](../../pocs/2025/2025_webasyst-installer-webasyst-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webasyst-installer.yaml
