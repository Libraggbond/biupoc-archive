---
title: 'crash-on-audit-fail: Shutdown on Audit Failure Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: crash-on-audit-fail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/crash-on-audit-fail.yaml
biupoc_url: https://poc.biu.life/ti/0eK6ujnRQtYW5xh0NBXvH5z6Drakh3Ln6MyUGB4pz6t9LhKABnPffTXe2ySrz-FnUFRg0Jj1YkIySlzvaCFJB1cNwGsQV6eV
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/audit-shut-down-system-immediately-if-unable-to-log-security-audits
- https://www.reddit.com/r/sysadmin/comments/187jlje/workaround_to_crashonauditfail_issue_for_windows/
- https://www.ultimatewindowssecurity.com/securitylog/encyclopedia/event.aspx?eventid=4906
- https://support.microsoft.com/en-au/topic/you-receive-a-stop-error-0xc0000244-audit-failed-error-message-during-the-shutdown-process-after-you-enable-the-crashonauditfail-setting-on-a-computer-that-is-running-windows-server-2008-or-windows-vista-dd0a1017-e550-7452-4d1d-f2e7c4b5d0c8
- https://mskb.pkisolutions.com/kb/888179
- https://access.redhat.com/solutions/6616171
- https://technet2.github.io/Wiki/articles/2312.services-denied-and-computers-unresponsive-when-security-event-log-is-full.html
- https://learn.microsoft.com/en-us/answers/questions/1160544/the-security-option-crash-on-audit-fail-has-no-eff
- https://techquerysolved.blogspot.com/2012/07/crash-on-audit-fail-setting.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
---

# crash-on-audit-fail: Shutdown on Audit Failure Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0eK6ujnRQtYW5xh0NBXvH5z6Drakh3Ln6MyUGB4pz6t9LhKABnPffTXe2ySrz-FnUFRg0Jj1YkIySlzvaCFJB1cNwGsQV6eV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：crash-on-audit-fail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the "Shutdown on Audit Failure" policy is disabled.The registry value should be set to "4,0" to prevent the system from shutting down if it cannot log security audit events.If set to "4,1", the system will shut down on audit failure, which could result in a denial-of-service condition.

## PoC

```yaml
id: crash-on-audit-fail

info:
  name: Shutdown on Audit Failure Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the "Shutdown on Audit Failure" policy is disabled.
    The registry value should be set to "4,0" to prevent the system from shutting down if it cannot log security audit events.
    If set to "4,1", the system will shut down on audit failure, which could result in a denial-of-service condition.
  impact: |
    Enabling this policy (value set to "4,1") may cause the system to shut down unexpectedly if audit logs cannot be written, potentially disrupting services and risking data loss.
  remediation: |
    Disable the policy by setting the CrashOnAuditFail value to "4,0". This can be done by:
    - Using the Registry Editor: Navigate to HKLM:\Software\Microsoft\Windows\CurrentVersion\Policies\System and set CrashOnAuditFail to "4,0".
    - Through Local Security Policy: Set "Audit: Shut down system immediately if unable to log security audits" to Disabled.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: account-management,code,windows-audit,kisa,policy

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
      $cfgPath = "C:\cfg.txt"
      secedit /export /cfg $cfgPath | Out-Null
      $cfg = Get-Content $cfgPath | Out-String
      if ($cfg -match "CrashOnAuditFail\s*=\s*(\S+)") {
          $value = $Matches[1].Trim()
          if ($value -eq "4,1") {
              "CRASH_ON_AUDIT_FAIL_ENABLED"
          } else {
              "CRASH_ON_AUDIT_FAIL_DISABLED"
          }
      } else {
          "CRASH_ON_AUDIT_FAIL_NOT_FOUND"
      }

    matchers:
      - type: word
        words:
          - "CRASH_ON_AUDIT_FAIL_ENABLED"
# digest: 490a00463044022007c2aca38559cd01cd500c5c6fd79aac025e09e5b81eb704d263ee7cd549e55102202518accc1cc2c845dbd42938cdf9c81fe5088c29fcd839627c5a5531c184c6db:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_crash-on-audit-fail-shutdown-on-audit-failure-check.yaml`](../../pocs/2025/2025_crash-on-audit-fail-shutdown-on-audit-failure-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/crash-on-audit-fail.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/audit-shut-down-system-immediately-if-unable-to-log-security-audits
- https://www.reddit.com/r/sysadmin/comments/187jlje/workaround_to_crashonauditfail_issue_for_windows/
- https://www.ultimatewindowssecurity.com/securitylog/encyclopedia/event.aspx?eventid=4906
- https://support.microsoft.com/en-au/topic/you-receive-a-stop-error-0xc0000244-audit-failed-error-message-during-the-shutdown-process-after-you-enable-the-crashonauditfail-setting-on-a-computer-that-is-running-windows-server-2008-or-windows-vista-dd0a1017-e550-7452-4d1d-f2e7c4b5d0c8
- https://mskb.pkisolutions.com/kb/888179
- https://access.redhat.com/solutions/6616171
- https://technet2.github.io/Wiki/articles/2312.services-denied-and-computers-unresponsive-when-security-event-log-is-full.html
- https://learn.microsoft.com/en-us/answers/questions/1160544/the-security-option-crash-on-audit-fail-has-no-eff
- https://techquerysolved.blogspot.com/2012/07/crash-on-audit-fail-setting.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
