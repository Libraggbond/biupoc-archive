---
title: 'reversible-encryption-passwords-enabled: Store Passwords Using Reversible Encryption Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: reversible-encryption-passwords-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/reversible-encryption-passwords-enabled.yaml
biupoc_url: https://poc.biu.life/ti/90jynz7e2jp5GXDhGiSWs3i3vVSGwyHlyxu8PySvagJDEinU57j8aqCbi38PgjSyF6JHrMYUT9l0feb8jbQguRhrnIGCpTDjcc5xKAtEBWoQXnqq_vGV8d0
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/store-passwords-using-reversible-encryption
- https://specopssoft.com/blog/active-directory-store-passwords-using-reversible-encryption/
- https://attack.mitre.org/techniques/T1556/005/
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_11_Stand-alone_v2.0.0_L1_Bitlocker.audit:4db6f8342ef781e04abb7c84f368c40c
- https://www.hackingarticles.in/credential-dumping-active-directory-reversible-encryption/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh994559(v=ws.11)
- https://calcomsoftware.com/ensure-store-passwords-using-reversible-encryption-is-set-to-disabled/
- https://security.stackexchange.com/questions/53031/storing-passwords-in-reversible-form-a-genuine-use-case
- https://www.manageengine.com/products/self-service-password/kb/ad-attributes/ms-ds-password-reversible-encryption-enabled.html
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=ReversibleEncryption
---

# reversible-encryption-passwords-enabled: Store Passwords Using Reversible Encryption Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/90jynz7e2jp5GXDhGiSWs3i3vVSGwyHlyxu8PySvagJDEinU57j8aqCbi38PgjSyF6JHrMYUT9l0feb8jbQguRhrnIGCpTDjcc5xKAtEBWoQXnqq_vGV8d0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：reversible-encryption-passwords-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system is set to store passwords using reversible encryption, which is equivalent to plaintext storage.

## PoC

```yaml
id: reversible-encryption-passwords-enabled

info:
  name: Store Passwords Using Reversible Encryption Enabled
  author: princechaddha
  severity: critical
  description: Checks if the system is set to store passwords using reversible encryption, which is equivalent to plaintext storage.
  impact: |
    Storing passwords using reversible encryption significantly weakens password security and is comparable to plaintext storage.
  remediation: |
    Disable the option to store passwords using reversible encryption to protect credentials.
  tags: windows,code,windows-audit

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
      Get-Module -ListAvailable -Name ActiveDirectory | % { Get-ADDefaultDomainPasswordPolicy | Select-Object -ExpandProperty ReversibleEncryptionEnabled }

    matchers:
      - type: word
        words:
          - "True"
# digest: 4a0a00473045022100ffbb4bbe9ae131967e095f860769bc4ee502b0e77336b1fa883b09ffdfe142130220792af56fd4628b4b3f37c1a9141d56ec5d996262f5f7d64d18dd3b159a7971ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_reversible-encryption-passwords-enabled-store-passwords-using-reversible-encryption-enable.yaml`](../../pocs/2025/2025_reversible-encryption-passwords-enabled-store-passwords-using-reversible-encryption-enable.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/reversible-encryption-passwords-enabled.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/store-passwords-using-reversible-encryption
- https://specopssoft.com/blog/active-directory-store-passwords-using-reversible-encryption/
- https://attack.mitre.org/techniques/T1556/005/
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_11_Stand-alone_v2.0.0_L1_Bitlocker.audit:4db6f8342ef781e04abb7c84f368c40c
- https://www.hackingarticles.in/credential-dumping-active-directory-reversible-encryption/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh994559(v=ws.11)
- https://calcomsoftware.com/ensure-store-passwords-using-reversible-encryption-is-set-to-disabled/
- https://security.stackexchange.com/questions/53031/storing-passwords-in-reversible-form-a-genuine-use-case
- https://www.manageengine.com/products/self-service-password/kb/ad-attributes/ms-ds-password-reversible-encryption-enabled.html
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=ReversibleEncryption
