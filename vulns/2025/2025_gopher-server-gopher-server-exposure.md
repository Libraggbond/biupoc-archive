---
title: 'gopher-server: Gopher Server - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Gopher Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gopher-server.yaml
biupoc_url: https://poc.biu.life/ti/RN8yvOz-j5LXUj6Xs3ATGG62kLEXP4j3bUqCSeZer9jIqeCf5iCMiouK9wc66KJl3wrBIsHt6WM
references:
- https://www.scribd.com/document/750003702/nykaa
- https://en.wikipedia.org/wiki/Gopher_(protocol)
- https://medium.com/@zoningxtr/ultimate-guide-to-gopher-protocol-from-basics-to-real-exploits-ed2fb788d8e0
- https://wiki.archlinux.org/title/Gopher
- https://nuskooler.github.io/enigma-bbs/servers/contentservers/gopher.html
- https://lowendbox.com/blog/running-a-gopher-server-on-a-vps-retro-internet-with-modern-tools/
- https://www.paritybit.ca/blog/setting-up-a-gopher-site/
- https://tedium.co/2017/06/22/modern-day-gopher-history/
- https://datatracker.ietf.org/doc/html/rfc1436
- https://medium.com/@zoningxtr/gopher-protocol-a-forgotten-protocol-with-modern-security-implications-932188d5c65e
---

# gopher-server: Gopher Server - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RN8yvOz-j5LXUj6Xs3ATGG62kLEXP4j3bUqCSeZer9jIqeCf5iCMiouK9wc66KJl3wrBIsHt6WM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Gopher Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gopher Server is exposed.

## PoC

```yaml
id: gopher-server

info:
  name: Gopher Server - Exposure
  author: DhiyaneshDk
  severity: medium
  description: Gopher Server is exposed.
  reference:
    - https://www.facebook.com/photo/?fbid=627579942745862&set=a.467014098802448
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Gopher Server"
  tags: misconfig,gopher,server,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Gopher Server'
          - 'Environment Variables'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fa8c7de339de74c67a747d86be0f57dcf0d2712b019ff33ce7f6230f4a5cf5ee0220531adc6b0e4e78190d38b5b998a2c6f6993544e76bd3a1241dc8bf64840cd9a7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gopher-server-gopher-server-exposure.yaml`](../../pocs/2025/2025_gopher-server-gopher-server-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gopher-server.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://en.wikipedia.org/wiki/Gopher_(protocol)
- https://medium.com/@zoningxtr/ultimate-guide-to-gopher-protocol-from-basics-to-real-exploits-ed2fb788d8e0
- https://wiki.archlinux.org/title/Gopher
- https://nuskooler.github.io/enigma-bbs/servers/contentservers/gopher.html
- https://lowendbox.com/blog/running-a-gopher-server-on-a-vps-retro-internet-with-modern-tools/
- https://www.paritybit.ca/blog/setting-up-a-gopher-site/
- https://tedium.co/2017/06/22/modern-day-gopher-history/
- https://datatracker.ietf.org/doc/html/rfc1436
- https://medium.com/@zoningxtr/gopher-protocol-a-forgotten-protocol-with-modern-security-implications-932188d5c65e
