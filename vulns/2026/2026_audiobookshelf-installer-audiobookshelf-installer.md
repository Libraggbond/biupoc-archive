---
title: 'audiobookshelf-installer: Audiobookshelf - Installer'
cve: ''
severity: 高危
type: ''
vendor: audiobookshelf
product: audiobookshelf
published: '2026-11-29'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/audiobookshelf-installer.yaml
biupoc_url: https://poc.biu.life/ti/e8r3_wrJYsosuMugqoPmpD4wHHfmaCK74P2xRr8czCtPzB0iIXUN088Hnic-YmzNiMEIVkKuLOi-b8A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/audiobookshelf-installer.yaml
---

# audiobookshelf-installer: Audiobookshelf - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e8r3_wrJYsosuMugqoPmpD4wHHfmaCK74P2xRr8czCtPzB0iIXUN088Hnic-YmzNiMEIVkKuLOi-b8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：audiobookshelf
- **收录日期**：2026-11-29
- **PoC 状态**：Public

## 描述

Detected Audiobookshelf server had not been initialized and no root user existed, allowing unauthenticated users to create the root account through the /init endpoint and gain full control of the server and its libraries.

## PoC

```yaml
id: audiobookshelf-installer

info:
  name: Audiobookshelf - Installer
  author: s4e-io
  severity: high
  description: |
    Detected Audiobookshelf server had not been initialized and no root user existed, allowing unauthenticated users to create the root account through the /init endpoint and gain full control of the server and its libraries.
  reference:
    - https://github.com/advplyr/audiobookshelf
    - https://github.com/advplyr/audiobookshelf/blob/v2.38.0/server/Server.js#L368-L390
  classification:
    cpe: cpe:2.3:a:audiobookshelf:audiobookshelf:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    vendor: audiobookshelf
    product: audiobookshelf
    shodan-query: http.title:"Audiobookshelf"
    fofa-query: title="Audiobookshelf"
  tags: misconfig,exposure,install,audiobookshelf

http:
  - method: GET
    path:
      - "{{BaseURL}}/status"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "\"app\":\"audiobookshelf\"", "\"isInit\":false", "\"ConfigPath\"")'
        condition: and

    extractors:
      - type: json
        json:
          - '.serverVersion'
# digest: 4b0a00483046022100c8b1bb2f5b710db1fe82e34dff9706cb9aec4f7341b72ce222c1d654cebc0b2b022100e7677048a96122f9d633244198e8106ca21037b64ed1531058d9d90486de13cd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_audiobookshelf-installer-audiobookshelf-installer.yaml`](../../pocs/2026/2026_audiobookshelf-installer-audiobookshelf-installer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/audiobookshelf-installer.yaml
