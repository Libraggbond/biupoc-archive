---
title: 'nagios-logserver-installer: Nagios Log Server - Install'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Nagios Log Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nagios-logserver-installer.yaml
biupoc_url: https://poc.biu.life/ti/dcZw4FWypKDDtdYe5bz1oA35VcF_y0DX0JfY0waLUzv6JogG9EQsbHhhjNF7L4_Mm1hdz9aLWm45QdyHgvjdwHy3o-g
references:
- https://assets.nagios.com/downloads/nagios-log-server/docs/Manual-Installation-Instructions-For-Nagios-Log-Server.pdf
- https://assets.nagios.com/downloads/nagios-log-server/guides/administrator/installation.php
- https://www.nagios.com/products/nagios-log-server/
- https://www.youtube.com/watch?v=96xsMMUe6AU
- https://www.youtube.com/watch?v=9SkH3fNmhGg
- https://www.youtube.com/watch?v=rL1iSeU3xEM
- https://medium.com/@anuketjain007/how-to-install-nagios-log-server-on-linux-server-techoism-com-d2d5b2da4a80
- https://library.nagios.com/videos/how-to-install-nagios-log-server-2024r2-using-esxi/
- https://assets.nagios.com/downloads/nagios-log-server/install.sh
---

# nagios-logserver-installer: Nagios Log Server - Install

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dcZw4FWypKDDtdYe5bz1oA35VcF_y0DX0JfY0waLUzv6JogG9EQsbHhhjNF7L4_Mm1hdz9aLWm45QdyHgvjdwHy3o-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Nagios Log Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the presence of a Nagios Log Server installation page, which can expose configuration setup information or initialization steps.

## PoC

```yaml
id: nagios-logserver-installer

info:
  name: Nagios Log Server - Install
  author: ritikchaddha
  severity: high
  description: |
    Detects the presence of a Nagios Log Server installation page, which can expose configuration setup information or initialization steps.
  metadata:
    verified: true
    max-request: 1
    fofa-query: title="Install &middot; Nagios Log Server"
    shodan-query: title:"Install &middot; Nagios Log Server"
  tags: misconfig,install,nagios,nagios-logserver,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/nagioslogserver/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Nagios Log Server"
          - "Install</a>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e95d917df842b3ca1f7745b1cecfa2b6f2dad3762c4190903156eaf25215d95302204ab884c22f2f39375fa203925bb380b42ebcdb40ba174e68366d10bb907b498b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nagios-logserver-installer-nagios-log-server-install.yaml`](../../pocs/2025/2025_nagios-logserver-installer-nagios-log-server-install.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nagios-logserver-installer.yaml
- https://assets.nagios.com/downloads/nagios-log-server/docs/Manual-Installation-Instructions-For-Nagios-Log-Server.pdf
- https://assets.nagios.com/downloads/nagios-log-server/guides/administrator/installation.php
- https://www.nagios.com/products/nagios-log-server/
- https://www.youtube.com/watch?v=96xsMMUe6AU
- https://www.youtube.com/watch?v=9SkH3fNmhGg
- https://www.youtube.com/watch?v=rL1iSeU3xEM
- https://medium.com/@anuketjain007/how-to-install-nagios-log-server-on-linux-server-techoism-com-d2d5b2da4a80
- https://library.nagios.com/videos/how-to-install-nagios-log-server-2024r2-using-esxi/
- https://assets.nagios.com/downloads/nagios-log-server/install.sh
