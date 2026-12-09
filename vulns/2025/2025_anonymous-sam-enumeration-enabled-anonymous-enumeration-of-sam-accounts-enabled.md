---
title: 'anonymous-sam-enumeration-enabled: Anonymous Enumeration of SAM Accounts Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Anonymous SAM Enumeration Enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/anonymous-sam-enumeration-enabled.yaml
biupoc_url: https://poc.biu.life/ti/5nwzIi5wo0HGCikqh0bR_6_S-_HfmKt4nXUVT-LCBd7NdvmLdRgNf-Qwq4pkaWWLlCT7uvt3MJCoQCG53Ba63xvEOmhxu-sXN_ofYPZ-oy6nwgE
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://calcomsoftware.com/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts/
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_Server_2016_STIG_v1.0.0_L1_MS.audit:d907a6ed86470d5014d8ac92f0c41b9c
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonShares
- https://supertechman.com.au/locking-down-windows-strengthening-security-by-disabling-anonymous-sam-enumeration-via-intune/
- https://www.windows-active-directory.com/how-to-deny-anonymous-enumeration-of-sam-accounts-using-gpo.html
- https://blueteamer.blogspot.com/2015/03/adventures-with-null-sessions-are-they.html
---

# anonymous-sam-enumeration-enabled: Anonymous Enumeration of SAM Accounts Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5nwzIi5wo0HGCikqh0bR_6_S-_HfmKt4nXUVT-LCBd7NdvmLdRgNf-Qwq4pkaWWLlCT7uvt3MJCoQCG53Ba63xvEOmhxu-sXN_ofYPZ-oy6nwgE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Anonymous SAM Enumeration Enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if anonymous users can enumerate Security Account Manager (SAM) accounts, posing a security risk.

## PoC

```yaml
id: anonymous-sam-enumeration-enabled

info:
  name: Anonymous Enumeration of SAM Accounts Enabled
  author: princechaddha
  severity: high
  description: Checks if anonymous users can enumerate Security Account Manager (SAM) accounts, posing a security risk.
  impact: |
    Anonymous enumeration of SAM accounts exposes user information that could be leveraged in further attacks.
  remediation: |
    Disable anonymous enumeration of SAM accounts to prevent unauthorized information gathering.
  tags: windows,sam,enumeration,anonymous,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'RestrictAnonymousSAM'

    matchers:
      - type: word
        words:
          - "restrictanonymoussam : 0"
# digest: 4a0a00473045022100cffaf676539e7cfa4172a9dc716c010db11df5bce825418a56fc2e5eac15e82c02202e5dddabe3d3f93be2bc4b93ee434d9a81b2d72a31ff00fcd93252533cd6c143:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_anonymous-sam-enumeration-enabled-anonymous-enumeration-of-sam-accounts-enabled.yaml`](../../pocs/2025/2025_anonymous-sam-enumeration-enabled-anonymous-enumeration-of-sam-accounts-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/anonymous-sam-enumeration-enabled.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://calcomsoftware.com/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts/
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_Server_2016_STIG_v1.0.0_L1_MS.audit:d907a6ed86470d5014d8ac92f0c41b9c
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonShares
- https://supertechman.com.au/locking-down-windows-strengthening-security-by-disabling-anonymous-sam-enumeration-via-intune/
- https://www.windows-active-directory.com/how-to-deny-anonymous-enumeration-of-sam-accounts-using-gpo.html
- https://blueteamer.blogspot.com/2015/03/adventures-with-null-sessions-are-they.html
