---
title: 'jackett-installer: Jackett - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Jackett
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jackett-installer.yaml
biupoc_url: https://poc.biu.life/ti/MHRXu_BZMVxGCwkeWDECmvkOqfRwgJLQv4mEXXOqtbnZd3uArHr-hW7B6vo7u-3h9DYu
references:
- https://github.com/Jackett/Jackett
- https://github.com/Jackett/Jackett/releases/latest/download/Jackett.Installer.Windows.exe
- https://github.com/Jackett/Jackett/releases
- https://sourceforge.net/projects/jackett.mirror/
- https://www.rapidseedbox.com/blog/guide-to-jackett
- https://evoseedbox.com/install-jackett-torrent-indexer-on-windows/
- https://jackett.en.uptodown.com/windows
- https://jackett.en.softonic.com/
- https://www.softpedia.com/get/Internet/Servers/Proxy-Servers/Jackett.shtml
---

# jackett-installer: Jackett - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MHRXu_BZMVxGCwkeWDECmvkOqfRwgJLQv4mEXXOqtbnZd3uArHr-hW7B6vo7u-3h9DYu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jackett
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jackett installer exposed.

## PoC

```yaml
id: jackett-installer

info:
  name: Jackett - Installer
  author: ritikchaddha
  severity: high
  description: |
    Jackett installer exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Stremio-Jackett"
  tags: install,jackett,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/configure"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Jackett"
          - "Install</a>"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ff8a6bb40356067d134b90f002591cfba580e6d460efd99be6a870e74113da2302205d947e447c84f108d1081bf37c04b2a38c1e9d2b0cd880b362d1e53860774892:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jackett-installer-jackett-installer.yaml`](../../pocs/2025/2025_jackett-installer-jackett-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jackett-installer.yaml
- https://github.com/Jackett/Jackett
- https://github.com/Jackett/Jackett/releases/latest/download/Jackett.Installer.Windows.exe
- https://github.com/Jackett/Jackett/releases
- https://sourceforge.net/projects/jackett.mirror/
- https://www.rapidseedbox.com/blog/guide-to-jackett
- https://evoseedbox.com/install-jackett-torrent-indexer-on-windows/
- https://jackett.en.uptodown.com/windows
- https://jackett.en.softonic.com/
- https://www.softpedia.com/get/Internet/Servers/Proxy-Servers/Jackett.shtml
