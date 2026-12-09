---
title: 'qloapps-installer: QloApps - Installation'
cve: ''
severity: 高危
type: ''
vendor: webkul
product: qloapps installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/qloapps-installer.yaml
biupoc_url: https://poc.biu.life/ti/7avpJXdqvcvK5fqc19oPOmWdEp-54_EX9NUzzcw_c-OQi7lQBkmTZpVMPOhb0-Okr-xtmtN9BF3--hk
references:
- https://qloapps.com/qloapps-installation-process/
- https://devdocs.qloapps.com/introduction/installation.html
- https://qloapps.com/download/
- https://github.com/Qloapps/QloApps
- https://hub.docker.com/r/webkul/qloapps_docker
- https://qloapps.com/install-qloapps/
- https://www.youtube.com/watch?v=tg-Xt0Vb2Nw
- https://www.youtube.com/watch?v=BWoifR8INCE
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/qloapps-installer.yaml
- https://cloudkul.com/blog/how-to-setup-qloapps-on-aws/
---

# qloapps-installer: QloApps - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7avpJXdqvcvK5fqc19oPOmWdEp-54_EX9NUzzcw_c-OQi7lQBkmTZpVMPOhb0-Okr-xtmtN9BF3--hk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：qloapps installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

QloApps Installation Assistant panel exposure.

## PoC

```yaml
id: qloapps-installer

info:
  name: QloApps - Installation
  author: ritikchaddha
  severity: high
  description: |
    QloApps Installation Assistant panel exposure.
  classification:
    cpe: cpe:2.3:a:webkul:qloapps:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: webkul
    product: qloapps
    fofa-query: title="QloApps Installation"
  tags: install,qloapps,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>QloApps Installation"
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 490a0046304402207aa32eb051e184c33c646f43c912117db0025f81000a9f4918d724762d8fb3e502205d9b5b102aa4a6f2dd8cf7e761459d584b4d22b5c00cd1f8ecb26f94f0804011:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_qloapps-installer-qloapps-installation.yaml`](../../pocs/2025/2025_qloapps-installer-qloapps-installation.yaml)


## 参考链接

- https://qloapps.com/qloapps-installation-process/
- https://devdocs.qloapps.com/introduction/installation.html
- https://qloapps.com/download/
- https://github.com/Qloapps/QloApps
- https://hub.docker.com/r/webkul/qloapps_docker
- https://qloapps.com/install-qloapps/
- https://www.youtube.com/watch?v=tg-Xt0Vb2Nw
- https://www.youtube.com/watch?v=BWoifR8INCE
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/qloapps-installer.yaml
- https://cloudkul.com/blog/how-to-setup-qloapps-on-aws/
