---
title: 'password-history-size-low: Password History Size Too Low'
cve: ''
severity: 中危
type: ''
vendor: ''
product: 未找到软件名称
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/password-history-size-low.yaml
biupoc_url: https://poc.biu.life/ti/KTQ4o11q46J8uwXIrK4lASZjs9cd8xErRLk7oppg7GJGqJ7mEFThx18eaCael79Sc2Oog6dvTV2wGfKqvjEhzmn2b7lf
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/enforce-password-history
- https://conditionalaccess.uk/blog/your-password-doesnt-meet-the-complexity-requirements/
- https://learn.microsoft.com/en-us/answers/questions/2763251/password-does-not-meet-length-complexity-or-histor
- https://www.loginradius.com/blog/identity/password-history-expiration-complexity
- https://www.vc3.com/blog/5-password-policy-guidelines-for-small-to-mid-size-businesses
- https://community.spiceworks.com/t/user-passwords-dont-meet-complexity-after-ad-password-policy-change/949028
---

# password-history-size-low: Password History Size Too Low

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KTQ4o11q46J8uwXIrK4lASZjs9cd8xErRLk7oppg7GJGqJ7mEFThx18eaCael79Sc2Oog6dvTV2wGfKqvjEhzmn2b7lf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：未找到软件名称
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the password history count is too low or not configured, allowing password reuse.

## PoC

```yaml
id: password-history-size-low

info:
  name: Password History Size Too Low
  author: princechaddha
  severity: medium
  description: Checks if the password history count is too low or not configured, allowing password reuse.
  impact: |
    A low or unset password history setting may allow users to reuse recently used passwords, increasing the risk of password compromise.
  remediation: |
    Increase the password history count to at least 24 previous passwords to prevent rapid reuse of old passwords.
  tags: password,history,code,windows-audit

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
      $policy = Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' -Name 'PasswordHistorySize' -ErrorAction SilentlyContinue; if ($null -eq $policy.PasswordHistorySize -or $policy.PasswordHistorySize -lt 24) { "Password history size is too low or not configured." }

    matchers:
      - type: word
        words:
          - "Password history size is too low or not configured."
# digest: 490a0046304402203e0102b187d0183a2057d5c8c378c59de1d3be9b3ac4e084186d449a42eaed2502205b7e4e1790f8bc3f7bc32838460f9c829cee60791954b8ff6c7fed09cd0bbf09:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-history-size-low-password-history-size-too-low.yaml`](../../pocs/2025/2025_password-history-size-low-password-history-size-too-low.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/password-history-size-low.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/enforce-password-history
- https://conditionalaccess.uk/blog/your-password-doesnt-meet-the-complexity-requirements/
- https://learn.microsoft.com/en-us/answers/questions/2763251/password-does-not-meet-length-complexity-or-histor
- https://www.loginradius.com/blog/identity/password-history-expiration-complexity
- https://www.vc3.com/blog/5-password-policy-guidelines-for-small-to-mid-size-businesses
- https://community.spiceworks.com/t/user-passwords-dont-meet-complexity-after-ad-password-policy-change/949028
