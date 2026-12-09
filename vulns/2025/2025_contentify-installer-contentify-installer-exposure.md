---
title: 'contentify-installer: Contentify Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Contentify Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/contentify-installer.yaml
biupoc_url: https://poc.biu.life/ti/QsJ3vclQBta9Ix5oqUi0zyLxwWe_pK8WpSISD8szPhXtdg6GyF5Okp8a3Cf2fYUwLwaq3PZ0JoyXtvlOlQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei
- https://github.com/Contentify/Contentify/issues/532
---

# contentify-installer: Contentify Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QsJ3vclQBta9Ix5oqUi0zyLxwWe_pK8WpSISD8szPhXtdg6GyF5Okp8a3Cf2fYUwLwaq3PZ0JoyXtvlOlQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Contentify Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Contentify is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: contentify-installer

info:
  name: Contentify Installer Exposure
  author: ritikchaddha
  severity: high
  description: Contentify is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,contentify,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Contentify - Step 1'
          - 'start the installation'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210087c013e2f6599afe9a44ae2906fbb883c05bad5eca247f80461cb0061fd52005022065c231bc2f4d0de7e6e7319153a767244af61f03d004fd2cd584608c84049f56:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_contentify-installer-contentify-installer-exposure.yaml`](../../pocs/2025/2025_contentify-installer-contentify-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/contentify-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei
- https://github.com/Contentify/Contentify/issues/532
