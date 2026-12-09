---
title: 'smb-signing: SMB Signing Not Required'
cve: ''
severity: 中危
type: ''
vendor: dionaea
product: smb-signing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-signing.yaml
biupoc_url: https://poc.biu.life/ti/tWQTzhk5I_e9aiWysmMcfXHkAQ4XQ3wob6I_IWYZLdM_4xTo4jpdmYIxvaIWf8x0df1p7AkeOCg
references:
- https://www.tenable.com/plugins/nessus/57608
- https://learn.microsoft.com/en-us/answers/questions/113723/smb-signing-not-required-vulnerability
- https://help.defense.com/en/articles/6714765-smb-signing-not-required-windows-vulnerability
- https://community.spiceworks.com/t/smb-signing-disabled-or-smb-signing-not-required/929995
- https://retest.dk/vulnerabilities-base/smb-signing-not-required-cve-2016-2115/?lang=en
- https://projectblack.io/blog/enable-smb-signing-gpo/
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing
- https://access.redhat.com/solutions/6992616
- https://redfoxsec.com/blog/how-to-find-and-fix-smb-signing-disabled-vulnerability/
- https://gispp.org/2020/07/29/smb-signing-digital/
---

# smb-signing: SMB Signing Not Required

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tWQTzhk5I_e9aiWysmMcfXHkAQ4XQ3wob6I_IWYZLdM_4xTo4jpdmYIxvaIWf8x0df1p7AkeOCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：smb-signing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Signing is not required on the remote SMB server. An unauthenticated, remote attacker can exploit this to conduct man-in-the-middle attacks against the SMB server.

## PoC

```yaml
id: smb-signing

info:
  name: SMB Signing Not Required
  author: pussycat0x
  severity: medium
  description: |
    Signing is not required on the remote SMB server. An unauthenticated, remote attacker can exploit this to conduct man-in-the-middle attacks against the SMB server.
  reference:
    - https://www.tenable.com/plugins/nessus/57608
    - https://nmap.org/nsedoc/scripts/smb2-security-mode.html
  metadata:
    verified: true
    max-request: 1
    shodan-query: port:445
    product: dionaea
    vendor: dionaea
  tags: js,network,smb,enum,vuln
javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      var m = require("nuclei/smb");
      var c = m.SMBClient();
      var response = c.ListSMBv2Metadata(Host, Port, User, Pass);
      Export(response);

    args:
      Host: "{{Host}}"
      Port: "445"
      User: "test"
      Pass: "test"

    matchers:
      - type: word
        words:
          - '"SigningEnabled": true'
          - '"SigningRequired": false'
        condition: and
# digest: 490a0046304402205f5c2e953552b87babd22e004b6007cfa09249332482fefed056a459c3d5a92902203d5b13ee00bbe82657fb99b181a5377d11c56b23adc467622ae6d693fc987696:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smb-signing-smb-signing-not-required.yaml`](../../pocs/2025/2025_smb-signing-smb-signing-not-required.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-signing.yaml
- https://www.tenable.com/plugins/nessus/57608
- https://learn.microsoft.com/en-us/answers/questions/113723/smb-signing-not-required-vulnerability
- https://help.defense.com/en/articles/6714765-smb-signing-not-required-windows-vulnerability
- https://community.spiceworks.com/t/smb-signing-disabled-or-smb-signing-not-required/929995
- https://retest.dk/vulnerabilities-base/smb-signing-not-required-cve-2016-2115/?lang=en
- https://projectblack.io/blog/enable-smb-signing-gpo/
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing
- https://access.redhat.com/solutions/6992616
- https://redfoxsec.com/blog/how-to-find-and-fix-smb-signing-disabled-vulnerability/
- https://gispp.org/2020/07/29/smb-signing-digital/
