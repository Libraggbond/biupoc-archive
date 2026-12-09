---
title: 'restrict-anonymous-access-disabled: Restrict Anonymous Access Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: restrict anonymous access disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/restrict-anonymous-access-disabled.yaml
biupoc_url: https://poc.biu.life/ti/iXW63JkUbvRxInBA84h9UxvnjCE4_WaeuCB4xUJ9OSOnRxAgXZLooW85vgS7sWEg36pG0zKQScNNMad1Ti5Z5YTOrGyceHv93DK3
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-restrict-anonymous-access-to-named-pipes-and-shares
- https://www.linkedin.com/pulse/enforce-least-privilege-restrict-anonymous-access-windows-barbosa-rijge
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://calcomsoftware.com/anonymous-user-setting/
- https://docs.netapp.com/us-en/ontap/smb-admin/configure-access-restrictions-anonymous-users-task.html
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonSAM
- https://www.windows-active-directory.com/restrict-anonymous-access-to-shares-and-named-pipes-via-gpo.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_Server_2016_STIG_v1.0.0_L1_MS.audit:d907a6ed86470d5014d8ac92f0c41b9c
- https://www.blumira.com/integration/how-to-disable-null-session-in-windows/
---

# restrict-anonymous-access-disabled: Restrict Anonymous Access Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iXW63JkUbvRxInBA84h9UxvnjCE4_WaeuCB4xUJ9OSOnRxAgXZLooW85vgS7sWEg36pG0zKQScNNMad1Ti5Z5YTOrGyceHv93DK3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：restrict anonymous access disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if anonymous access restrictions are disabled.

## PoC

```yaml
id: restrict-anonymous-access-disabled

info:
  name: Restrict Anonymous Access Disabled
  author: princechaddha
  severity: high
  description: Verifies if anonymous access restrictions are disabled.
  impact: |
    Disabling restrictions on anonymous access could expose sensitive information and increase the attack surface.
  remediation: |
    Enable anonymous access restrictions by setting the RestrictAnonymous registry key to 1 or 2.
  tags: windows,anonymous-access,code,windows-audit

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
      $restrictAnonymous = Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'RestrictAnonymous'
      Write-Host "RestrictAnonymous: $($restrictAnonymous.RestrictAnonymous)"

    matchers:
      - type: word
        words:
          - "RestrictAnonymous: 0"
# digest: 490a004630440220302018a51e25deddf2e713e2f715feaa0d993f330bc3540a1231daa119016f1a022050ed95a1686cf7d7d92fd816f602bf5ce499511b1081ff5ef4d7556e778aafef:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_restrict-anonymous-access-disabled-restrict-anonymous-access-disabled.yaml`](../../pocs/2025/2025_restrict-anonymous-access-disabled-restrict-anonymous-access-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/restrict-anonymous-access-disabled.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-restrict-anonymous-access-to-named-pipes-and-shares
- https://www.linkedin.com/pulse/enforce-least-privilege-restrict-anonymous-access-windows-barbosa-rijge
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://calcomsoftware.com/anonymous-user-setting/
- https://docs.netapp.com/us-en/ontap/smb-admin/configure-access-restrictions-anonymous-users-task.html
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonSAM
- https://www.windows-active-directory.com/restrict-anonymous-access-to-shares-and-named-pipes-via-gpo.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_Server_2016_STIG_v1.0.0_L1_MS.audit:d907a6ed86470d5014d8ac92f0c41b9c
- https://www.blumira.com/integration/how-to-disable-null-session-in-windows/
