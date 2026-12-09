---
title: 'admin-account-rename: Administrator Account Rename Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Administrator Account
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/admin-account-rename.yaml
biupoc_url: https://poc.biu.life/ti/4ev31fXjWjoMuNa_Skufjs_c7wrx9TA1eoYTC498jUC-S6oipWDt9hlpHs4QlSSSJ7XTZZiF7hJK1l9dmpd7tLYhWnDjLA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/rename-administrator-and-guest-account
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=AcctsRename
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13249949319
---

# admin-account-rename: Administrator Account Rename Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4ev31fXjWjoMuNa_Skufjs_c7wrx9TA1eoYTC498jUC-S6oipWDt9hlpHs4QlSSSJ7XTZZiF7hJK1l9dmpd7tLYhWnDjLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Administrator Account
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the default Administrator account has been renamed to help prevent targeted brute-force attacks.

## PoC

```yaml
id: admin-account-rename

info:
  name: Administrator Account Rename Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the default Administrator account has been renamed to help prevent targeted brute-force attacks.
  impact: |
    Retaining the default Administrator account name gives attackers a predictable target for password guessing attempts on a privileged account.
  remediation: |
    Rename the Administrator account using Local Security Policy or the following command-line instruction:
    > wmic UserAccount where Name="administrator" call Rename Name="NEW_NAME"
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: account-management,code,windows-audit,kisa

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
      # Check SID ending with -500 (built-in Administrator)
      $adminAccount = Get-LocalUser | Where-Object { $_.SID -like '*-500' }
      if ($adminAccount.Name -eq 'Administrator') {
          "ADMINISTRATOR_ACCOUNT_NOT_RENAMED"
      } else {
          "ADMINISTRATOR_ACCOUNT_RENAMED"
      }

    matchers:
      - type: word
        words:
          - "ADMINISTRATOR_ACCOUNT_NOT_RENAMED"
# digest: 490a0046304402204f1082ed779670c36e0c0dbdd6b5877646019c207108132bedf0b2930b7dc152022009b7488b88083a38073d52e1ef4b9a33c21321f0fc1acc490a78e529ca983432:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_admin-account-rename-administrator-account-rename-check.yaml`](../../pocs/2025/2025_admin-account-rename-administrator-account-rename-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/admin-account-rename.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/rename-administrator-and-guest-account
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=AcctsRename
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13249949319
