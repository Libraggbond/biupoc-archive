---
title: 'admin-group-minimal: Minimum Administrator Group Membership Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: admin-group-minimal
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/admin-group-minimal.yaml
biupoc_url: https://poc.biu.life/ti/JFAQoCT6oVKkWjqIZUeYD_XPLvpBZe77mAxfF1uOvHZKH7KyfZP9YdPFy33rYExIotLFp61tH8nQLeM13NBvp4ULmuOe3WT500EPSjEfFH2Z
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-g--securing-administrators-groups-in-active-directory
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/implementing-least-privilege-administrative-models
---

# admin-group-minimal: Minimum Administrator Group Membership Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JFAQoCT6oVKkWjqIZUeYD_XPLvpBZe77mAxfF1uOvHZKH7KyfZP9YdPFy33rYExIotLFp61tH8nQLeM13NBvp4ULmuOe3WT500EPSjEfFH2Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：admin-group-minimal
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that only essential accounts are members of the Administrators group. Excess or unnecessary accounts can increase the system's vulnerability to compromise.

## PoC

```yaml
id: admin-group-minimal

info:
  name: Minimum Administrator Group Membership Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure that only essential accounts are members of the Administrators group. Excess or unnecessary accounts can increase the system's vulnerability to compromise.
  impact: |
    Additional accounts in the Administrators group can be leveraged by attackers to gain unauthorized access and execute administrative tasks.
  remediation: |
    Remove unneeded accounts from the Administrators group using:
    > net localgroup administrators [AccountName] /del
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: account-management,code,windows-audit,kisa,admin-group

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
      $output = net localgroup administrators | Out-String
      $lines = $output -split "`n"
      $start = $false
      $accounts = @()
      foreach ($line in $lines) {
          # Identify the start of the member list by the separator line
          if ($line -match "^-+") {
              $start = $true
              continue
          }
          # End the member list when reaching the completion message
          if ($start -and $line -match "The command completed successfully") {
              break
          }
          if ($start -and $line.Trim() -ne "") {
              $accounts += $line.Trim()
          }
      }
      # Assume that only one account (the built-in administrator or a renamed equivalent) is necessary.
      if ($accounts.Count -gt 1) {
          "EXTRA_ADMIN_ACCOUNTS_FOUND"
      } else {
          "ADMIN_GROUP_MINIMAL"
      }

    matchers:
      - type: word
        words:
          - "EXTRA_ADMIN_ACCOUNTS_FOUND"
# digest: 4a0a004730450221009c36aa2068e623df764f3863f6e970940153bfea01b831b33ad12afb14df3cd102207572f13bba45b95343961cc8a22a4b2b999dfb784f64eb62ce42dae81795f360:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_admin-group-minimal-minimum-administrator-group-membership-check.yaml`](../../pocs/2025/2025_admin-group-minimal-minimum-administrator-group-membership-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/admin-group-minimal.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-g--securing-administrators-groups-in-active-directory
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/implementing-least-privilege-administrative-models
