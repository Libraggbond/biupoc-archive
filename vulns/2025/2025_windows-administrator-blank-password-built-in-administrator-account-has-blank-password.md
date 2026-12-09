---
title: 'windows-administrator-blank-password: Built-in Administrator Account Has Blank Password'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows administrator
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-administrator-blank-password.yaml
biupoc_url: https://poc.biu.life/ti/aD0GcH0ZUddBmk_ydXsMSsMDCf9s7kKOtJIOamYCQzqgW9ismQbs2VxmX2OEklV4tR4ZjbhB3Uti4FFCpuVawRYS5PiyB-biXVo6K-kXTI10jTyiUtuFxbFzzozEJw
references:
- https://learn.microsoft.com/en-us/windows-hardware/customize/desktop/unattend/microsoft-windows-shell-setup-useraccounts-administratorpassword
- https://www.tenable.com/plugins/nessus/26918
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-limit-local-account-use-of-blank-passwords-to-console-logon-only
- https://nuclei-templates.com/vulnerability/dast/
- https://northwave-cybersecurity.com/threat-intel-research/abusing-empty-passwords-during-your-next-red-teaming-engagement
- https://specopssoft.com/blog/find-ad-accounts-using-password-not-required-blank-password/
- https://www.ninjaone.com/blog/enable-or-disable-built-in-administrator-account-in-windows-11/
- https://superuser.com/questions/1568419/risk-of-windows-10-with-no-password
---

# windows-administrator-blank-password: Built-in Administrator Account Has Blank Password

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aD0GcH0ZUddBmk_ydXsMSsMDCf9s7kKOtJIOamYCQzqgW9ismQbs2VxmX2OEklV4tR4ZjbhB3Uti4FFCpuVawRYS5PiyB-biXVo6K-kXTI10jTyiUtuFxbFzzozEJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows administrator
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the built-in Administrator account has a blank password.

## PoC

```yaml
id: windows-administrator-blank-password

info:
  name: Built-in Administrator Account Has Blank Password
  author: princechaddha
  severity: high
  description: Checks if the built-in Administrator account has a blank password.
  impact: |
    An Administrator account with a blank password can be easily compromised.
  remediation: |
    Set a strong password for the built-in Administrator account.
  tags: windows,administrator,password,code,windows-audit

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
      $PasswordRequired = (net user Administrator | Select-String "Password required").Line
      Write-Host "$PasswordRequired"

    matchers:
      - type: word
        words:
          - "Password required            No"
# digest: 4b0a00483046022100d8af242aae5de0a820d83edf8e7d366870463297a7981ed71cf000348342d466022100829f655b70e38081b6ffb3847fd7691e98f4fc77c00fef77f4545d14d1e5886b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-administrator-blank-password-built-in-administrator-account-has-blank-password.yaml`](../../pocs/2025/2025_windows-administrator-blank-password-built-in-administrator-account-has-blank-password.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-administrator-blank-password.yaml
- https://learn.microsoft.com/en-us/windows-hardware/customize/desktop/unattend/microsoft-windows-shell-setup-useraccounts-administratorpassword
- https://www.tenable.com/plugins/nessus/26918
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-limit-local-account-use-of-blank-passwords-to-console-logon-only
- https://nuclei-templates.com/vulnerability/dast/
- https://northwave-cybersecurity.com/threat-intel-research/abusing-empty-passwords-during-your-next-red-teaming-engagement
- https://specopssoft.com/blog/find-ad-accounts-using-password-not-required-blank-password/
- https://www.ninjaone.com/blog/enable-or-disable-built-in-administrator-account-in-windows-11/
- https://superuser.com/questions/1568419/risk-of-windows-10-with-no-password
