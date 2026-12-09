---
title: 'account-lockout-threshold: Account Lockout Threshold Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: account lockout threshold
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/account-lockout-threshold.yaml
biupoc_url: https://poc.biu.life/ti/a6sYlzY9Rf7h5xXL2hprDQv3-Op_Y0YiN1Cqq-t_dAQjWorKJVb94HKdiwDZaA4AF1R1KQaaOUjCsm986nwbus4IsQ
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold
- https://learn.microsoft.com/en-us/services-hub/unified/health/remediation-steps-ad/set-the-account-lockout-threshold-to-the-recommended-value
- https://www.ninjaone.com/blog/change-account-lockout-threshold/
- https://www.pcmatic.com/blog/windows-account-lockout-threshold/
- https://www.tenable.com/audits/items/MSCT_Windows_11_25H2_v1.0.0.audit:655ed6c5e8a52df5caa2b42c2064ca9b
- https://www.sciencedirect.com/topics/computer-science/account-lockout-policy
- https://www.elevenforum.com/t/change-account-lockout-threshold-in-windows-11.7892/
- https://www.manageengine.com/products/active-directory-audit/kb/best-practices/account-lockout-best-practices.html
- https://horizon-secured.com/2026/02/20/machine-account-lockout-threshold/
- https://netwrix.com/en/resources/guides/account-lockout-best-practices/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
---

# account-lockout-threshold: Account Lockout Threshold Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a6sYlzY9Rf7h5xXL2hprDQv3-Op_Y0YiN1Cqq-t_dAQjWorKJVb94HKdiwDZaA4AF1R1KQaaOUjCsm986nwbus4IsQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：account lockout threshold
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the account lockout threshold is configured to 5 or fewer invalid login attempts to reduce the risk of brute-force attacks.

## PoC

```yaml
id: account-lockout-threshold

info:
  name: Account Lockout Threshold Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the account lockout threshold is configured to 5 or fewer invalid login attempts to reduce the risk of brute-force attacks.
  impact: |
    An absent or misconfigured lockout threshold permits unlimited password guessing attempts, significantly increasing the risk of account compromise.
  remediation: |
    Set the lockout threshold using:
    > net accounts /lockoutthreshold:5
    or configure it via Local Security Policy under:
    Account Lockout Policy → Account lockout threshold.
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
      $netAccountsOutput = net accounts
      $thresholdLine = $netAccountsOutput | Where-Object { $_ -match "Lockout threshold:" }
      if ($thresholdLine) {
          # "Lockout threshold:"
          $matches = [regex]::Match($thresholdLine, "Lockout threshold:\s+(\S+)")
          if ($matches.Success) {
              $value = $matches.Groups[1].Value.Trim()
              if ($value -eq "0" -or $value -eq "Never") {
                  Write-Output "ACCOUNT_LOCKOUT_THRESHOLD_NOT_SET"
              }
              elseif ([int]$value -gt 5) {
                  Write-Output "ACCOUNT_LOCKOUT_THRESHOLD_EXCEEDS_MAX"
              }
              else {
                  Write-Output "ACCOUNT_LOCKOUT_THRESHOLD_OK"
              }
          }
          else {
              Write-Output "ACCOUNT_LOCKOUT_THRESHOLD_NOT_FOUND"
          }
      }
      else {
          Write-Output "ACCOUNT_LOCKOUT_THRESHOLD_NOT_FOUND"
      }

    matchers:
      - type: word
        words:
          - "ACCOUNT_LOCKOUT_THRESHOLD_NOT_SET"
          - "ACCOUNT_LOCKOUT_THRESHOLD_EXCEEDS_MAX"
        condition: or
# digest: 4a0a00473045022034a847143c2c8fb95385c179c5f7470c39ab50890f000ed24a3035ea0f25870a022100fc81ac665ad1b19de6dee7a2dca9825d4b1788f9c7d1864fe911258bf7d12018:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_account-lockout-threshold-account-lockout-threshold-check.yaml`](../../pocs/2025/2025_account-lockout-threshold-account-lockout-threshold-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/account-lockout-threshold.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold
- https://learn.microsoft.com/en-us/services-hub/unified/health/remediation-steps-ad/set-the-account-lockout-threshold-to-the-recommended-value
- https://www.ninjaone.com/blog/change-account-lockout-threshold/
- https://www.pcmatic.com/blog/windows-account-lockout-threshold/
- https://www.tenable.com/audits/items/MSCT_Windows_11_25H2_v1.0.0.audit:655ed6c5e8a52df5caa2b42c2064ca9b
- https://www.sciencedirect.com/topics/computer-science/account-lockout-policy
- https://www.elevenforum.com/t/change-account-lockout-threshold-in-windows-11.7892/
- https://www.manageengine.com/products/active-directory-audit/kb/best-practices/account-lockout-best-practices.html
- https://horizon-secured.com/2026/02/20/machine-account-lockout-threshold/
- https://netwrix.com/en/resources/guides/account-lockout-best-practices/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
