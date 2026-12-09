---
title: 'mDNS-enum: mDNS Enumeration'
cve: ''
severity: 低危
type: ''
vendor: ''
product: mDNS enum
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/udp/misconfiguration/mdns-enum.yaml
biupoc_url: https://poc.biu.life/ti/X59cX5MEHR8ka64L_arfl34ISgZdlNM_xXOemdGYgqMUL_-Hn3OjzZDYVbidlFGO
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/udp/misconfiguration/mdns-enum.yaml
- https://github.com/evilsocket/spycast
- https://markhaa.se/posts/multicast-dns-for-pen-testers/
- https://hacktricks.wiki/en/network-services-pentesting/5353-udp-multicast-dns-mdns.html
- https://www.darkoperator.com/blog/2012/7/11/mdnsrecon.html
- https://en.wikipedia.org/wiki/Multicast_DNS
---

# mDNS-enum: mDNS Enumeration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X59cX5MEHR8ka64L_arfl34ISgZdlNM_xXOemdGYgqMUL_-Hn3OjzZDYVbidlFGO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：mDNS enum
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

mDNS may disclose details about services running on a local network. When mDNS traffic is accessible from the public Internet, attackers can exploit it to map internal services. If exposure is suspected, perform enumeration with tools such as dig to collect additional information.

## PoC

```yaml
id: mDNS-enum

info:
  name: mDNS Enumeration
  author: matejsmycka
  severity: low
  description: |
    mDNS may disclose details about services running on a local network. When mDNS traffic is accessible from the public Internet, attackers can exploit it to map internal services. If exposure is suspected, perform enumeration with tools such as dig to collect additional information.
  metadata:
    verified: true
    shodan-query: port:5353
  tags: dns,udp,mdns,enum,js,enum

javascript:
  - pre-condition: |
      isUDPPortOpen(Host,Port);

    code: |
      let c = require("nuclei/net");
      let conn = c.Open('udp', `${Host}:${Port}`);
      // same as dig @<HOST> -p 5353 _services._dns-sd._udp.local PTR
      let packet = "e3bc01200001000000000001095f7365727669636573075f646e732d7364045f756470056c6f63616c00000c000100002904d000000000000c000a00083e6e072b14fd0be3"
      conn.SendHex(packet);
      let resp = conn.Recv(512);
      resp;

    args:
      Host: "{{Host}}"
      Port: 5353

    matchers:
      - type: dsl
        dsl:
          - "success == true"

    extractors:
      - type: regex
        regex:
          - "workstation"
          - "http"
          - "smb"
          - "qmobile"
          - "qdiscover"
          - "ftp"
          - "nut"
          - "dacp"
          - "airplay"
          - "device-info"
          - "home-assistant"
          - "spotify-connect"
          - "sftp-ssh"
          - "ssh"
          - "afpovertcp"
          - "googlecast"
          - "printer"
          - "occam"
# digest: 4b0a00483046022100e5549b8c050e75530c058f5ebca15ac24c21135dda65f2f8a998185208f19223022100dde4a9a4fb4caef734a7747820fbe3220086871a055861b6779c3fc428bf748c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mdns-enum-mdns-enumeration.yaml`](../../pocs/2025/2025_mdns-enum-mdns-enumeration.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/udp/misconfiguration/mdns-enum.yaml
- https://github.com/evilsocket/spycast
- https://markhaa.se/posts/multicast-dns-for-pen-testers/
- https://hacktricks.wiki/en/network-services-pentesting/5353-udp-multicast-dns-mdns.html
- https://www.darkoperator.com/blog/2012/7/11/mdnsrecon.html
- https://en.wikipedia.org/wiki/Multicast_DNS
