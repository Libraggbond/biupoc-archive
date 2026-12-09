---
title: 'windows-stored-network-credentials-allowed: Credentials storage for Network Authentication allowed'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-stored-network-credentials-allowed.yaml
biupoc_url: https://poc.biu.life/ti/Fn3Y43alzASvT2X1kXIZjouY1aLhDXDLD1r4x4DHlVO--aQMn8DTBD_SwVmiHTcJ6hpvJDaNPcmxVIJOrBEy6bbv5pHz1h_rcppRWPEzVWKfvuS4mYvb5Xhn8-HtPALNSepe
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-storage-of-passwords-and-credentials-for-network-authentication
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NAstorage
- https://superuser.com/questions/1406323/disable-credential-storage-of-network-shared-folders-in-windows-clients
- https://www.tenable.com/audits/items/CIS_DC_SERVER_2012_Level_2_v2.2.0.audit:9c929ad7cfef3c556abe333378206531
- https://www.edugeek.net/forums/topic/1761-do-not-allow-storage-of-credentials-for-network-authenticati/
- https://horizon-secured.com/2026/02/20/do-not-allow-storage-of-passwords-and-credentials-for-network-authentication/
- https://4sysops.com/archives/manage-stored-windows-passwords/
---

# windows-stored-network-credentials-allowed: Credentials storage for Network Authentication allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fn3Y43alzASvT2X1kXIZjouY1aLhDXDLD1r4x4DHlVO--aQMn8DTBD_SwVmiHTcJ6hpvJDaNPcmxVIJOrBEy6bbv5pHz1h_rcppRWPEzVWKfvuS4mYvb5Xhn8-HtPALNSepe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system allows storage of credentials for network authentication.

## PoC

```yaml
id: windows-stored-network-credentials-allowed

info:
  name: Credentials storage for Network Authentication allowed
  author: princechaddha
  severity: medium
  description: Checks if the system allows storage of credentials for network authentication.
  impact: |
    Storing credentials for network authentication can be exploited to compromise network security.
  remediation: |
    Disable the storage of network credentials to enhance security.
  tags: windows,credentials,code,windows-audit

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
      (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa').DisableDomainCreds

    matchers:
      - type: word
        words:
          - "0"
# digest: 4a0a00473045022044d88ab63cd8a9f02dbe9b581199e770cb8e35cc08f9a5affdedc60bcb6f8ee5022100ff207716082f3852867fbbde08d5f68a2651a9d57350f42ed31da6083fee61f9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-stored-network-credentials-allowed-credentials-storage-for-network-authentication.yaml`](../../pocs/2025/2025_windows-stored-network-credentials-allowed-credentials-storage-for-network-authentication.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-stored-network-credentials-allowed.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-storage-of-passwords-and-credentials-for-network-authentication
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NAstorage
- https://superuser.com/questions/1406323/disable-credential-storage-of-network-shared-folders-in-windows-clients
- https://www.tenable.com/audits/items/CIS_DC_SERVER_2012_Level_2_v2.2.0.audit:9c929ad7cfef3c556abe333378206531
- https://www.edugeek.net/forums/topic/1761-do-not-allow-storage-of-credentials-for-network-authenticati/
- https://horizon-secured.com/2026/02/20/do-not-allow-storage-of-passwords-and-credentials-for-network-authentication/
- https://4sysops.com/archives/manage-stored-windows-passwords/
