---
title: 'password-cleartext-encryption: Store Passwords Using Reversible Encryption Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password cleartext encryption
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/password-cleartext-encryption.yaml
biupoc_url: https://poc.biu.life/ti/WZGpeL3wNTSRSmvhiEIQr7dwApRRiNsEkbICL2SW5DtX5_-gq1pyi0nnDb03MKxykBsUKJVj-sNl4e9GCRpZ6Cp4hqKOPQxNmMThGNFuq0yueYMdOYLr5FqgANQ
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/store-passwords-using-reversible-encryption
- https://specopssoft.com/blog/active-directory-store-passwords-using-reversible-encryption/
- https://attack.mitre.org/techniques/T1556/005/
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_11_Stand-alone_v2.0.0_L1_Bitlocker.audit:4db6f8342ef781e04abb7c84f368c40c
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://adsecurity.org/?p=2053
- https://www.hackingarticles.in/credential-dumping-active-directory-reversible-encryption/
---

# password-cleartext-encryption: Store Passwords Using Reversible Encryption Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WZGpeL3wNTSRSmvhiEIQr7dwApRRiNsEkbICL2SW5DtX5_-gq1pyi0nnDb03MKxykBsUKJVj-sNl4e9GCRpZ6Cp4hqKOPQxNmMThGNFuq0yueYMdOYLr5FqgANQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password cleartext encryption
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the "Store passwords using reversible encryption" policy is set to Disabled. If enabled, it can allow stored passwords to be retrieved in plaintext, posing a serious security risk.

## PoC

```yaml
id: password-cleartext-encryption

info:
  name: Store Passwords Using Reversible Encryption Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the "Store passwords using reversible encryption" policy is set to Disabled. If enabled, it can allow stored passwords to be retrieved in plaintext, posing a serious security risk.
  impact: |
    If this setting is enabled, attackers could potentially recover user passwords, leading to unauthorized access and compromise of network resources.
  remediation: |
    Disable this policy using one of the following methods:
    - Command Line: Export the security configuration, set ClearTextPassword=0, and reapply it using secedit.
    - GUI: Open Local Security Policy → Account Policies → Password Policy → "Store passwords using reversible encryption" and set it to Disabled.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: code,windows-audit,kisa,account-management,password-policy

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
      # Export security settings to a configuration file
      secedit /export /cfg C:\cfg.txt | Out-Null
      $cfg = Get-Content C:\cfg.txt | Out-String
      if ($cfg -match "ClearTextPassword\s*=\s*(\d)") {
          $value = $Matches[1]
          if ($value -eq "1") {
              "CLEAR_TEXT_PASSWORD_ENABLED"
          } else {
              "CLEAR_TEXT_PASSWORD_DISABLED"
          }
      } else {
          "CLEAR_TEXT_PASSWORD_NOT_FOUND"
      }

    matchers:
      - type: word
        words:
          - "CLEAR_TEXT_PASSWORD_ENABLED"
# digest: 490a0046304402206180f772353986ee4ee889d90160f393e2ebc4aa0522f36d6f7c786b055b70b9022012eaa06861d6d4669161f399c0c732efcc36cb235c906f501355a7dc2506a1b6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-cleartext-encryption-store-passwords-using-reversible-encryption-check.yaml`](../../pocs/2025/2025_password-cleartext-encryption-store-passwords-using-reversible-encryption-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/password-cleartext-encryption.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/store-passwords-using-reversible-encryption
- https://specopssoft.com/blog/active-directory-store-passwords-using-reversible-encryption/
- https://attack.mitre.org/techniques/T1556/005/
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_11_Stand-alone_v2.0.0_L1_Bitlocker.audit:4db6f8342ef781e04abb7c84f368c40c
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://adsecurity.org/?p=2053
- https://www.hackingarticles.in/credential-dumping-active-directory-reversible-encryption/
