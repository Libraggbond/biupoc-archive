---
title: 'smb-allow-unencrypted-passwords: Unencrypted Passwords to SMB Servers Allowed'
cve: ''
severity: 高危
type: ''
vendor: dionaea
product: smb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/smb-allow-unencrypted-passwords.yaml
biupoc_url: https://poc.biu.life/ti/iLETIPqlE4QczxpjL4fcYYUq4o4_vCyK4h3QOrzHpLYXRY3Qfz6Bkm2Tx_xTgBAjbBNnkAXARRTRZTX5dOsBHe3ub5L0ramztwBi9vF-8zif0zfbyw
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/microsoft-network-client-send-unencrypted-password-to-third-party-smb-servers
- https://www.syxsense.com/securityarticles/cis_benchmarks/syx-1033-12269.html
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj852262(v=ws.11)
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=MSNCsmb
- https://www.manageengine.com/products/active-directory-audit/kb/security-policy-settings/microsoft-network-client-send-unencrypted-password-to-third-party-smb-servers.html
- https://www.eventsentry.com/validationscripts/guid/9cce3400-f772-4b0c-8f12-11157e102f87
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2012_Level_1_v3.0.0.audit:e2c922a61b8adbce0908b1dcf3af96fa
- https://www.windows-active-directory.com/gpo-to-prevent-sending-unencrypted-passwords-to-third-party-smb-servers.html
- http://www.richardsramblings.com/2002/11/disabling-encrypted-passwords/
---

# smb-allow-unencrypted-passwords: Unencrypted Passwords to SMB Servers Allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iLETIPqlE4QczxpjL4fcYYUq4o4_vCyK4h3QOrzHpLYXRY3Qfz6Bkm2Tx_xTgBAjbBNnkAXARRTRZTX5dOsBHe3ub5L0ramztwBi9vF-8zif0zfbyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if the system allows sending unencrypted passwords to third-party SMB servers, which is a security risk.

## PoC

```yaml
id: smb-allow-unencrypted-passwords

info:
  name: Unencrypted Passwords to SMB Servers Allowed
  author: princechaddha
  severity: high
  description: Verifies if the system allows sending unencrypted passwords to third-party SMB servers, which is a security risk.
  impact: |
    Sending unencrypted passwords over the network can lead to credential theft by attackers.
  remediation: |
    Configure SMB to prevent sending unencrypted passwords.
  tags: smb,password,unencrypted,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Parameters' -Name 'EnablePlainTextPassword'

    matchers:
      - type: word
        words:
          - "EnablePlainTextPassword : 1"
# digest: 4a0a00473045022100fe751ada2e3137106aa9c43e14361e5f8a64ce7a14c68254aae3f27b340f5d42022021708df9f8489ad6e468e9e55596a6c3ad82051413eaa3bd87576c6c19139d30:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smb-allow-unencrypted-passwords-unencrypted-passwords-to-smb-servers-allowed.yaml`](../../pocs/2025/2025_smb-allow-unencrypted-passwords-unencrypted-passwords-to-smb-servers-allowed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/smb-allow-unencrypted-passwords.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/microsoft-network-client-send-unencrypted-password-to-third-party-smb-servers
- https://www.syxsense.com/securityarticles/cis_benchmarks/syx-1033-12269.html
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj852262(v=ws.11)
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=MSNCsmb
- https://www.manageengine.com/products/active-directory-audit/kb/security-policy-settings/microsoft-network-client-send-unencrypted-password-to-third-party-smb-servers.html
- https://www.eventsentry.com/validationscripts/guid/9cce3400-f772-4b0c-8f12-11157e102f87
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2012_Level_1_v3.0.0.audit:e2c922a61b8adbce0908b1dcf3af96fa
- https://www.windows-active-directory.com/gpo-to-prevent-sending-unencrypted-passwords-to-third-party-smb-servers.html
- http://www.richardsramblings.com/2002/11/disabling-encrypted-passwords/
