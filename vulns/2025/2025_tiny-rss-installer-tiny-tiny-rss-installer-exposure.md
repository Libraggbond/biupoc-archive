---
title: 'tiny-rss-installer: Tiny Tiny RSS Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: tt-rss
product: tiny rss installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tiny-rss-installer.yaml
biupoc_url: https://poc.biu.life/ti/GYeAx9iuVtaFqDL7zKWdPXkEJA4xm-IwhIwvnPl6mYlKnMCpiNM_2uSOOookTspwM_nYY1U6yPeEWkO0CZzVUA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://www.sectorlink.com/cloud/applications/tinytinyrss
- https://gist.github.com/ba7be38701cb896f8e73
- https://tt-rss.org/docs/Installation-Guide.html
- https://mariushosting.com/how-to-install-tiny-tiny-rss-on-your-synology-nas/
- https://wiki.archlinux.org/title/Tiny_Tiny_RSS
- https://github.com/clue/docker-ttrss
- https://installatron.com/tinytinyrss
- https://davidbeath.com/posts/installing-tiny-tiny-rss-from-scratch.html
- https://tt-rss.org/
---

# tiny-rss-installer: Tiny Tiny RSS Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GYeAx9iuVtaFqDL7zKWdPXkEJA4xm-IwhIwvnPl6mYlKnMCpiNM_2uSOOookTspwM_nYY1U6yPeEWkO0CZzVUA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：tiny rss installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tiny Tiny RSS is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: tiny-rss-installer

info:
  name: Tiny Tiny RSS Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Tiny Tiny RSS is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:tt-rss:tiny_tiny_rss:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: tt-rss
    product: tiny_tiny_rss
    shodan-query: title:"Tiny Tiny RSS - Installer"
  tags: misconfig,tiny,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Tiny Tiny RSS - Installer'
          - 'Test configuration'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f9511597e401ae45b8cca562c56e6f01d0599f6bc25a6b3f1d557a0485669d4c0221008f296ff25420353da50d5116a96f8b83d4f744397e0703c0f24a0bc52c30bddf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tiny-rss-installer-tiny-tiny-rss-installer-exposure.yaml`](../../pocs/2025/2025_tiny-rss-installer-tiny-tiny-rss-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tiny-rss-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://www.sectorlink.com/cloud/applications/tinytinyrss
- https://gist.github.com/ba7be38701cb896f8e73
- https://tt-rss.org/docs/Installation-Guide.html
- https://mariushosting.com/how-to-install-tiny-tiny-rss-on-your-synology-nas/
- https://wiki.archlinux.org/title/Tiny_Tiny_RSS
- https://github.com/clue/docker-ttrss
- https://installatron.com/tinytinyrss
- https://davidbeath.com/posts/installing-tiny-tiny-rss-from-scratch.html
- https://tt-rss.org/
