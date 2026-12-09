---
title: 'unnecessary-accounts-check: Unnecessary Accounts Detection'
cve: ''
severity: 中危
type: ''
vendor: ''
product: unnecessary accounts
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/unnecessary-accounts-check.yaml
biupoc_url: https://poc.biu.life/ti/DtdTch9LULar4Y31jq021MqlO2dkCWYyyvwD9zUTZuDKUlcc7oOEbg6QAnXfAfwZGqxx4FEwHb5P2iX4oAkyTx9u3Uw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13249949319
---

# unnecessary-accounts-check: Unnecessary Accounts Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DtdTch9LULar4Y31jq021MqlO2dkCWYyyvwD9zUTZuDKUlcc7oOEbg6QAnXfAfwZGqxx4FEwHb5P2iX4oAkyTx9u3Uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：unnecessary accounts
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify local user accounts that deviate from default settings and could present security risks.

## PoC

```yaml
id: unnecessary-accounts-check

info:
  name: Unnecessary Accounts Detection
  author: nukunga[SungHyunJeon]
  severity: medium
  description:
    Identify local user accounts that deviate from default settings and could present security risks.
  impact: |
    Unmanaged accounts expand the attack surface, making credential-based attacks such as brute-force and password spraying more likely.
  remediation: |
    Delete unnecessary accounts by running:
    - > net user [account_name] /delete
    - Or disable them via Local Security Policy.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: account-management,security-audit,code,windows-audit,kisa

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
      # Default system accounts SID patterns
      $protectedSIDs = @('*-500', '*-501', '*-503', '*-504')
      # Get all non-default local users
      $users = Get-LocalUser | Where-Object {
          $_.SID -notlike $protectedSIDs[0] -and
          $_.SID -notlike $protectedSIDs[1] -and
          $_.SID -notlike $protectedSIDs[2] -and
          $_.SID -notlike $protectedSIDs[3]
      }
      # Output results
      if ($users) {
          $userList = $users.Name -join '|'
          "UNNECESSARY_ACCOUNTS_FOUND: $userList"
      } else {
          "NO_UNNECESSARY_ACCOUNTS"
      }

    matchers:
      - type: word
        words:
          - "UNNECESSARY_ACCOUNTS_FOUND:"
        part: body
# digest: 4a0a004730450221008a48585ba39dac74e089e350c9f13dcdb3967121ce24f5e39c3397fee0881e72022073c2b7cd07c39a8e4d3bca7c127017c253c1125fcd96d71312390de684319ef8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unnecessary-accounts-check-unnecessary-accounts-detection.yaml`](../../pocs/2025/2025_unnecessary-accounts-check-unnecessary-accounts-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/unnecessary-accounts-check.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13249949319
