---
title: 'smb-shares: SMB Shares - Enumeration'
cve: ''
severity: 低危
type: ''
vendor: dionaea
product: SMB Shares
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-shares.yaml
biupoc_url: https://poc.biu.life/ti/zOF0B2pONnQWLKgB7grMjm8neKAgX9-GynUhUO5KhWHQ1O3kYFFQALaCfjgzJ816za21CFKbLrQ
references:
- https://nmap.org/nsedoc/scripts/smb-enum-shares.html
- https://www.hackingarticles.in/a-little-guide-to-smb-enumeration/
- https://0xdf.gitlab.io/cheatsheets/smb-enum
- https://www.geeksforgeeks.org/ethical-hacking/smb-enumeration/
- https://medium.com/@taliyabilal765/smb-enumeration-guide-b2cb5cfb20e6
- https://arnavtripathy98.medium.com/smb-enumeration-for-penetration-testing-e782a328bf1b
- https://www.alexbilz.com/post/2023-09-03-introduction-to-smbscan/
- https://www.netexec.wiki/smb-protocol/enumeration/enumerate-shares-and-access
- https://hackviser.com/tactics/pentesting/services/smb
- https://www.fortra.com/resources/vulnerabilities/smb-shares-enumeration
---

# smb-shares: SMB Shares - Enumeration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zOF0B2pONnQWLKgB7grMjm8neKAgX9-GynUhUO5KhWHQ1O3kYFFQALaCfjgzJ816za21CFKbLrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SMB Shares
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Attempts to list shares using the srvsvc.NetShareEnumAll MSRPC function and retrieve more information about them using srvsvc.NetShareGetInfo. If access to those functions is denied, a list of common share names are checked.

## PoC

```yaml
id: smb-shares

info:
  name: SMB Shares - Enumeration
  author: pussycat0x
  severity: low
  description: |
    Attempts to list shares using the srvsvc.NetShareEnumAll MSRPC function and retrieve more information about them using srvsvc.NetShareGetInfo. If access to those functions is denied, a list of common share names are checked.
  reference:
    - https://nmap.org/nsedoc/scripts/smb-enum-shares.html
  metadata:
    verified: true
    max-request: 1
    shodan-query: port:445
    product: dionaea
    vendor: dionaea
  tags: js,network,smb,enum,auth,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      var m = require("nuclei/smb");
      var c = m.SMBClient();
      var response = c.ListShares(Host, Port, User, Pass);
      Export(response);

    args:
      Host: "{{Host}}"
      Port: "445"
      User: "{{usernames}}"
      Pass: "{{passwords}}"
    attack: clusterbomb
    payloads:
      usernames:
        - ' '
        - 'admin'
        - 'administrator'
        - 'guest'
      passwords:
        - ' '
        - 'admin'
        - 'password'
        - 'guest'

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'response != "[]"'
          - 'success == true'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100e9e4a5c9835473be4c6e40c8da0fbe8c522ba1428691ce44c63fcad761c78f9b0221009a535574356fac2f5cc6bb75c01c9ad92e5c854c1589bade769044fd875fd70f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smb-shares-smb-shares-enumeration.yaml`](../../pocs/2025/2025_smb-shares-smb-shares-enumeration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-shares.yaml
- https://nmap.org/nsedoc/scripts/smb-enum-shares.html
- https://www.hackingarticles.in/a-little-guide-to-smb-enumeration/
- https://0xdf.gitlab.io/cheatsheets/smb-enum
- https://www.geeksforgeeks.org/ethical-hacking/smb-enumeration/
- https://medium.com/@taliyabilal765/smb-enumeration-guide-b2cb5cfb20e6
- https://arnavtripathy98.medium.com/smb-enumeration-for-penetration-testing-e782a328bf1b
- https://www.alexbilz.com/post/2023-09-03-introduction-to-smbscan/
- https://www.netexec.wiki/smb-protocol/enumeration/enumerate-shares-and-access
- https://hackviser.com/tactics/pentesting/services/smb
- https://www.fortra.com/resources/vulnerabilities/smb-shares-enumeration
