---
title: 'ampache-music-installer: Ampache Music Installer'
cve: ''
severity: 高危
type: ''
vendor: ampache
product: ampache music installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ampache-music-installer.yaml
biupoc_url: https://poc.biu.life/ti/QNirgDXiGmwsB0c4pbymg5h-HAmQjl5z52YKZkJJSB1o-Ia4qxlFVzl98QLAbNXtxSTO2zf21IO-tJQ
references:
- https://ampache.org/
- https://github.com/ampache/ampache
- https://ampache.org/docs/installation/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://ampache.org/docs/installation/windows-installation-guide/
- https://wiki.opensourceisawesome.com/books/music-streaming/page/ampache-music-streaming-server
- https://ampache.en.softonic.com/
- https://www.softaculous.com/apps/music/Ampache
- https://ampache.org/old/demo.html
- https://www.digitalocean.com/community/tutorials/how-to-install-the-ampache-music-streaming-server-on-ubuntu-18-04
---

# ampache-music-installer: Ampache Music Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QNirgDXiGmwsB0c4pbymg5h-HAmQjl5z52YKZkJJSB1o-Ia4qxlFVzl98QLAbNXtxSTO2zf21IO-tJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ampache music installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ampache Music is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: ampache-music-installer

info:
  name: Ampache Music Installer
  author: tess
  severity: high
  description: Ampache Music is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:ampache:ampache:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: ampache
    product: ampache
    shodan-query: title:"For the Love of Music - Installation"
  tags: misconfig,ampache,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Ampache :: For the Love of Music - Installation"
          - "Choose Installation Language"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bb9c5f40b553a9e592586376729fea17f99a0427694dafad3f29069593522fd302205b406b40646eaf9e4ea6de92765c945e0e70093bc2321cc75665a3f48ff05303:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ampache-music-installer-ampache-music-installer.yaml`](../../pocs/2025/2025_ampache-music-installer-ampache-music-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ampache-music-installer.yaml
- https://ampache.org/
- https://github.com/ampache/ampache
- https://ampache.org/docs/installation/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.7
- https://ampache.org/docs/installation/windows-installation-guide/
- https://wiki.opensourceisawesome.com/books/music-streaming/page/ampache-music-streaming-server
- https://ampache.en.softonic.com/
- https://www.softaculous.com/apps/music/Ampache
- https://ampache.org/old/demo.html
- https://www.digitalocean.com/community/tutorials/how-to-install-the-ampache-music-streaming-server-on-ubuntu-18-04
