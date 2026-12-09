---
title: 'openfire-setup: Openfire Setup - Exposure'
cve: ''
severity: 高危
type: ''
vendor: igniterealtime
product: openfire
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openfire-setup.yaml
biupoc_url: https://poc.biu.life/ti/Imr4zl8hiXedSaOYcU7zpcA_x_2HbJljtzFZxDpm3Vs3M3IabbCQAHbJRpEL8JlYN9o-zyv_gILo
references:
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://discourse.igniterealtime.org/t/blog-describing-openfire-setup/93506
- https://download.igniterealtime.org/openfire/docs/5.0.0/documentation/install-guide.html
- https://web.mit.edu/ghudson/dev/openfire-trunk/documentation/docs/install-guide.html
- https://download.igniterealtime.org/openfire/docs/4.1.0/documentation/install-guide.html
- https://www.thefanclub.co.za/how-to/how-setup-im-voip-server-using-openfire-ubuntu
- https://blog.e-zest.com/openfire-server-configuration
- https://medium.com/@dgeorgiev06/running-your-own-openfire-server-for-chat-and-video-conferencing-5241e91e2cba
---

# openfire-setup: Openfire Setup - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Imr4zl8hiXedSaOYcU7zpcA_x_2HbJljtzFZxDpm3Vs3M3IabbCQAHbJRpEL8JlYN9o-zyv_gILo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：openfire
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a Openfire Setup Page.

## PoC

```yaml
id: openfire-setup

info:
  name: Openfire Setup - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a Openfire Setup Page.
  classification:
    cpe: cpe:2.3:a:igniterealtime:openfire:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: igniterealtime
    product: openfire
    shodan-query: html:"Welcome to Openfire Setup"
  tags: install,openfire,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/index.jsp"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Welcome to Openfire Setup"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204690f87b5a76a285284bf075552126bc225a7e58d88bf5ba852f1f3dc267e29d022100b69be924b1ea76f91b4e927c1ebe39dac7800583eb07f87147c35ff7d9ff6a74:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_openfire-setup-openfire-setup-exposure.yaml`](../../pocs/2025/2025_openfire-setup-openfire-setup-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openfire-setup.yaml
- https://mygit.osfipin.com/release/157148884
- https://www.scribd.com/document/750003702/nykaa
- https://discourse.igniterealtime.org/t/blog-describing-openfire-setup/93506
- https://download.igniterealtime.org/openfire/docs/5.0.0/documentation/install-guide.html
- https://web.mit.edu/ghudson/dev/openfire-trunk/documentation/docs/install-guide.html
- https://download.igniterealtime.org/openfire/docs/4.1.0/documentation/install-guide.html
- https://www.thefanclub.co.za/how-to/how-setup-im-voip-server-using-openfire-ubuntu
- https://blog.e-zest.com/openfire-server-configuration
- https://medium.com/@dgeorgiev06/running-your-own-openfire-server-for-chat-and-video-conferencing-5241e91e2cba
