---
title: 'shaarli-installer: Shaarli - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: shaarli_project
product: shaarli
published: '2026-12-04'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/shaarli-installer.yaml
biupoc_url: https://poc.biu.life/ti/WhF2nXQkxvtwHWuQlwyq_rwVjr1etlPvJ3AOq3iTimCbXZ0878wNY8gTzPEem5TRn4p9qTlhk1t_8GxU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/shaarli-installer.yaml
---

# shaarli-installer: Shaarli - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WhF2nXQkxvtwHWuQlwyq_rwVjr1etlPvJ3AOq3iTimCbXZ0878wNY8gTzPEem5TRn4p9qTlhk1t_8GxU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：shaarli
- **收录日期**：2026-12-04
- **PoC 状态**：Public

## 描述

Shaarli contains an installer exposure caused by the /install setup form staying reachable without authentication until the first configuration is saved, letting remote attackers set the administrator credentials and take over the instance.

## PoC

```yaml
id: shaarli-installer

info:
  name: Shaarli - Installer Exposure
  author: s4e-io
  severity: high
  description: |
    Shaarli contains an installer exposure caused by the /install setup form staying reachable without authentication until the first configuration is saved, letting remote attackers set the administrator credentials and take over the instance.
  reference:
    - https://github.com/shaarli/Shaarli
    - https://shaarli.readthedocs.io/en/master/Installation/
  classification:
    cpe: cpe:2.3:a:shaarli_project:shaarli:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    verified: true
    vendor: shaarli_project
    product: shaarli
    fofa-query: body="Shaarli" && icon_hash="-1588935085"
  tags: misconfig,exposure,install,shaarli,vuln

http:
  - raw:
      - |
        GET /install HTTP/1.1
        Host: {{Hostname}}
      - |
        GET /?do=install HTTP/1.1
        Host: {{Hostname}}

    redirects: true
    max-redirects: 4

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/html")'
          - 'contains_all(body, "installform", "setlogin", "setpassword", "Install Shaarli")'
        condition: and
# digest: 4b0a00483046022100f54bcb29c3a41204990ab41b441dc1ab5ecf2ef06b67890bf13525b661f39c45022100a2f50946529cf49655bc36a2355d3a8462cba8a8f5de4d2aaf711c84ef513934:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_shaarli-installer-shaarli-installer-exposure.yaml`](../../pocs/2026/2026_shaarli-installer-shaarli-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/shaarli-installer.yaml
