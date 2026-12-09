---
title: 'x11-unauth-access: x11 - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: x11
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/x11/x11-unauth-access.yaml
biupoc_url: https://poc.biu.life/ti/lvQspYCxqjo2q-4aJ4ioWEWsb4f-lPwQoYBz5jbYqBn5Eb5gCUo6Dj77R2v5cFm3U_dwvEKRupNd-i1oA6B9zw
references:
- https://www.tenable.com/plugins/nessus/19948
- https://www.infosecinstitute.com/resources/hacking/exploiting-x11-unauthenticated-access/
- https://access.redhat.com/solutions/306273
- https://medium.com/geekculture/exploiting-x11-unauthenticated-access-cc0e2184cece
- https://sensepost.com/blog/2016/xrdp-exploiting-unauthenticated-x-windows-sessions/
- https://www.bordergate.co.uk/pentesting-x11/
- https://www.pentestpad.com/port-exploit/port-6000-x11-x-window-system
- https://www.hackingarticles.in/penetration-testing-on-x11-server/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/x11/x11-unauth-access.yaml
- https://hacktricks.wiki/en/network-services-pentesting/6000-pentesting-x11.html
---

# x11-unauth-access: x11 - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lvQspYCxqjo2q-4aJ4ioWEWsb4f-lPwQoYBz5jbYqBn5Eb5gCUo6Dj77R2v5cFm3U_dwvEKRupNd-i1oA6B9zw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：x11
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To check if you can connect to a remote X server, send an X11 initial connection request to TCP port 6000+n (where n is the display number). The response success byte (0x00 or 0x01) indicates if you are allowed; if successful, the script will display "X server access is granted," confirming that an attacker can connect to the X server

## PoC

```yaml
id: x11-unauth-access

info:
  name: x11 - Unauthenticated Access
  author: pussycat0x
  severity: high
  description: |
    To check if you can connect to a remote X server, send an X11 initial connection request to TCP port 6000+n (where n is the display number). The response success byte (0x00 or 0x01) indicates if you are allowed; if successful, the script will display "X server access is granted," confirming that an attacker can connect to the X server
  reference:
    - https://nmap.org/nsedoc/scripts/x11-access.html
    - https://book.hacktricks.xyz/network-services-pentesting/6000-pentesting-x11
    - https://www.hackingarticles.in/penetration-testing-on-x11-server/
  metadata:
    shodan-query: "Open X Server:"
    verified: true
    max-request: 1
  tags: x11,network,js,remote,unauth,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      let packet = bytes.NewBuffer();
      const c = require("nuclei/net");
      const cmd = "l\u0000\u000b\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000\u0000"
      packet.WriteString(cmd)
      let conn = c.Open('tcp', `${Host}:${Port}`);
      conn.SendHex(packet.Hex());
      const result = conn.RecvFull();

      let accessGranted;

      if (result.length >= 8 && result[0] === 1 ) {
      accessGranted = "x11 Unauth Access - Detected";
        } else {
          conn.Close();
        }

      accessGranted

    args:
      Host: "{{Host}}"
      Port: 6000

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450220225f1b40240d73e25a41e9f86a54617a0a71ba44b300c24e7a6afcbaee7cb75d022100d50c9300365239a89c43aed2124d274883e678d5e53a2b8260b189c240112163:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_x11-unauth-access-x11-unauthenticated-access.yaml`](../../pocs/2025/2025_x11-unauth-access-x11-unauthenticated-access.yaml)


## 参考链接

- https://www.tenable.com/plugins/nessus/19948
- https://www.infosecinstitute.com/resources/hacking/exploiting-x11-unauthenticated-access/
- https://access.redhat.com/solutions/306273
- https://medium.com/geekculture/exploiting-x11-unauthenticated-access-cc0e2184cece
- https://sensepost.com/blog/2016/xrdp-exploiting-unauthenticated-x-windows-sessions/
- https://www.bordergate.co.uk/pentesting-x11/
- https://www.pentestpad.com/port-exploit/port-6000-x11-x-window-system
- https://www.hackingarticles.in/penetration-testing-on-x11-server/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/x11/x11-unauth-access.yaml
- https://hacktricks.wiki/en/network-services-pentesting/6000-pentesting-x11.html
