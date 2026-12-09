---
title: 'smb-signing-not-required: SMB Signing Not Required'
cve: ''
severity: 高危
type: ''
vendor: dionaea
product: smb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/smb-signing-not-required.yaml
biupoc_url: https://poc.biu.life/ti/aWlrpB6YP7ChlyFyrwmt4oJqQf9edjpHXSWqta2H4nSxWtSuBMeV-bP96Tp_fA0m0K3_fqx9eZdR9o9Xoumi2A
references:
- https://www.tenable.com/plugins/nessus/57608
- https://learn.microsoft.com/en-us/answers/questions/113723/smb-signing-not-required-vulnerability
- https://help.defense.com/en/articles/6714765-smb-signing-not-required-windows-vulnerability
- https://retest.dk/vulnerabilities-base/smb-signing-not-required-cve-2016-2115/?lang=en
- https://community.spiceworks.com/t/smb-signing-disabled-or-smb-signing-not-required/929995
- https://medium.com/@EternalSec/smb-signing-not-required-the-silent-door-your-network-left-open-ae65777f23db
- https://buffaloamericas.com/resources/SMB_Signing_not_required
- https://github.com/Pennyw0rth/NetExec-Wiki/blob/main/smb-protocol/enumeration/smb-signing-not-required.md
- https://access.redhat.com/solutions/6992616
- https://projectblack.io/blog/enable-smb-signing-gpo/
---

# smb-signing-not-required: SMB Signing Not Required

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aWlrpB6YP7ChlyFyrwmt4oJqQf9edjpHXSWqta2H4nSxWtSuBMeV-bP96Tp_fA0m0K3_fqx9eZdR9o9Xoumi2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if SMB signing is not required, exposing SMB communications to man-in-the-middle attacks.

## PoC

```yaml
id: smb-signing-not-required

info:
  name: SMB Signing Not Required
  author: princechaddha
  severity: high
  description: Checks if SMB signing is not required, exposing SMB communications to man-in-the-middle attacks.
  impact: |
    Not requiring SMB signing allows for tampering of data in transit, enabling man-in-the-middle attacks.
  remediation: |
    Configure SMB to require security signatures for communication.
  tags: windows,smb,signing,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters' -Name 'RequireSecuritySignature'

    matchers:
      - type: word
        words:
          - "requiresecuritysignature : 0"
# digest: 4a0a00473045022100b2dcff88005d225121f7d83c8b8c4478dff859539f616ee196f00e9bacfc3c270220111b6a93b764bcb732e77880347e664790eca1b9e30c14d54ecdc08837fc2c24:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smb-signing-not-required-smb-signing-not-required.yaml`](../../pocs/2025/2025_smb-signing-not-required-smb-signing-not-required.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/smb-signing-not-required.yaml
- https://www.tenable.com/plugins/nessus/57608
- https://learn.microsoft.com/en-us/answers/questions/113723/smb-signing-not-required-vulnerability
- https://help.defense.com/en/articles/6714765-smb-signing-not-required-windows-vulnerability
- https://retest.dk/vulnerabilities-base/smb-signing-not-required-cve-2016-2115/?lang=en
- https://community.spiceworks.com/t/smb-signing-disabled-or-smb-signing-not-required/929995
- https://medium.com/@EternalSec/smb-signing-not-required-the-silent-door-your-network-left-open-ae65777f23db
- https://buffaloamericas.com/resources/SMB_Signing_not_required
- https://github.com/Pennyw0rth/NetExec-Wiki/blob/main/smb-protocol/enumeration/smb-signing-not-required.md
- https://access.redhat.com/solutions/6992616
- https://projectblack.io/blog/enable-smb-signing-gpo/
