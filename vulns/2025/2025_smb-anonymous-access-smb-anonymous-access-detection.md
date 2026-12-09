---
title: 'smb-anonymous-access: SMB Anonymous Access Detection'
cve: ''
severity: 高危
type: ''
vendor: dionaea
product: SMB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-anonymous-access.yaml
biupoc_url: https://poc.biu.life/ti/Y8ijC_lRnW-saBh5IT_34PgWllDcbh0c49YrAlPmzZeGGEkrPBqXX-IW7dTOj9vAFk77YAqVghlTFlpnuvytwyfH
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-anonymous-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/smb-anonymous-access_27119
- https://www.cobalt.io/vulnerability-wiki/inf1/network-anonymous-smb-file-shares
- https://github.com/actuated/smb-anon-shares
- https://www.paloaltonetworks.com/cyberpedia/what-are-smb-null-sessions
- https://arnavtripathy98.medium.com/smb-enumeration-for-penetration-testing-e782a328bf1b
- https://docs.netapp.com/us-en/ontap/smb-admin/configure-access-restrictions-anonymous-users-task.html
- https://hackviser.com/tactics/pentesting/services/smb
- https://www.fortra.com/resources/vulnerabilities/null-session-availablesmb
---

# smb-anonymous-access: SMB Anonymous Access Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y8ijC_lRnW-saBh5IT_34PgWllDcbh0c49YrAlPmzZeGGEkrPBqXX-IW7dTOj9vAFk77YAqVghlTFlpnuvytwyfH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SMB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects anonymous access to SMB shares on a remote server.

## PoC

```yaml
id: smb-anonymous-access

info:
  name: SMB Anonymous Access Detection
  author: pussycat0x
  severity: high
  description: |
    Detects anonymous access to SMB shares on a remote server.
  reference:
    - https://wadcoms.github.io/wadcoms/SMBClient-List-Shares-Anonymous/
  metadata:
    verified: true
    max-request: 1
    shodan-query: port:445
    product: dionaea
    vendor: dionaea
  tags: js,network,smb,enum,misconfig,vuln
javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      var m = require("nuclei/smb");
      var c = m.SMBClient();
      var response = c.ListShares(Host,Port,User,Pass);
      Export(response);

    args:
      Host: "{{Host}}"
      Port: "445"
      User: " "
      Pass: " "

    matchers:
      - type: dsl
        dsl:
          - success == true
          - contains(response, "IPC$")
        condition: and

    extractors:
      - type: json
        json:
          - '.[]'
# digest: 490a0046304402200889586efac83c0ef9d940a4a96d0eebe820e0ae74a0efac7f247eff9cc4a31c0220036346b5d0e3d959dcdd644cb821b9764eaf21045caf2347cd809d522defa23d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smb-anonymous-access-smb-anonymous-access-detection.yaml`](../../pocs/2025/2025_smb-anonymous-access-smb-anonymous-access-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/smb/smb-anonymous-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/smb-anonymous-access_27119
- https://www.cobalt.io/vulnerability-wiki/inf1/network-anonymous-smb-file-shares
- https://github.com/actuated/smb-anon-shares
- https://www.paloaltonetworks.com/cyberpedia/what-are-smb-null-sessions
- https://arnavtripathy98.medium.com/smb-enumeration-for-penetration-testing-e782a328bf1b
- https://docs.netapp.com/us-en/ontap/smb-admin/configure-access-restrictions-anonymous-users-task.html
- https://hackviser.com/tactics/pentesting/services/smb
- https://www.fortra.com/resources/vulnerabilities/null-session-availablesmb
