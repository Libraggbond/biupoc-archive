---
title: 'freshrss-installer: FreshRSS - Installation'
cve: ''
severity: 高危
type: ''
vendor: freshrss
product: FreshRSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/freshrss-installer.yaml
biupoc_url: https://poc.biu.life/ti/pxVFejPsoGmhdQg4ZMftRC5s70y_oht3Colg0vWO4OS2f-HcTh9cmowELT9lFz7pzjKXdEux_ul8E39L
references:
- https://freshrss.github.io/FreshRSS/en/admins/03_Installation.html
- https://github.com/FreshRSS/FreshRSS
- https://freshrss.github.io/FreshRSS/en/admins/06_LinuxInstall.html
- https://freshrss.org/index.html
- https://github.com/FreshRSS/FreshRSS#installation
- https://mariushosting.com/how-to-install-freshrss-on-your-synology-nas/
- https://elest.io/open-source/freshrss/resources/installation-guide
- https://tanzi-media.com/Blogs/Technology/Instructional/Freshrss_Manual
- https://www.sectorlink.com/cloud/applications/freshrss
- https://www.kualo.com/webhosting/freshrss-hosting
---

# freshrss-installer: FreshRSS - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pxVFejPsoGmhdQg4ZMftRC5s70y_oht3Colg0vWO4OS2f-HcTh9cmowELT9lFz7pzjKXdEux_ul8E39L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：FreshRSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FreshRSS Installation panel has been exposed.

## PoC

```yaml
id: freshrss-installer

info:
  name: FreshRSS - Installation
  author: ritikchaddha
  severity: high
  description: |
    FreshRSS Installation panel has been exposed.
  classification:
    cpe: cpe:2.3:a:freshrss:freshrss:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: freshrss
    product: freshrss
    fofa-query: title="Installation · FreshRSS"
  tags: freshrss,misconfig,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/i/?rid"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Installation · FreshRSS'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a27011704a426c837a622fdc1999ce269b7843bd2f25cee5d88870d76b664033022100dd2229a458650d7a1d47f8b5d27d944c59d26b7c04ee60c97449ec711fab73f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_freshrss-installer-freshrss-installation.yaml`](../../pocs/2025/2025_freshrss-installer-freshrss-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/freshrss-installer.yaml
- https://freshrss.github.io/FreshRSS/en/admins/03_Installation.html
- https://github.com/FreshRSS/FreshRSS
- https://freshrss.github.io/FreshRSS/en/admins/06_LinuxInstall.html
- https://freshrss.org/index.html
- https://github.com/FreshRSS/FreshRSS#installation
- https://mariushosting.com/how-to-install-freshrss-on-your-synology-nas/
- https://elest.io/open-source/freshrss/resources/installation-guide
- https://tanzi-media.com/Blogs/Technology/Instructional/Freshrss_Manual
- https://www.sectorlink.com/cloud/applications/freshrss
- https://www.kualo.com/webhosting/freshrss-hosting
