---
title: 'winrm-allows-unencrypted-traffic: WinRM Allows Unencrypted Traffic'
cve: ''
severity: 高危
type: ''
vendor: ''
product: WinRM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-allows-unencrypted-traffic.yaml
biupoc_url: https://poc.biu.life/ti/aY4INe8Hs_rmATzVXAYLF7CnBcWTPgOIOZgiR3YMfiElHdGDOBbn0mwVHw4hBtX3OkZ8rj00kwN6qBXXS-TIE9ad_9H0ugo6ULi7
references:
- https://devblogs.microsoft.com/powershell/compromising-yourself-with-winrms-allowunencrypted-true/
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-05-23/finding/V-205817
- https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-remotemanagement
- https://stackoverflow.com/questions/1469791/powershell-v2-remoting-how-do-you-enable-unencrypted-traffic
- https://serverfault.com/questions/1053340/winrm-basic-authentication-issue-unencrypted-traffic-is-currently-disabled-i
- https://www.tenable.com/audits/items/MSCT_Windows_10_1809_v1.0.0.audit:ce31ec4284461b3beb9c60a4a2aee267
- https://www.reddit.com/r/AskNetsec/comments/2tfzk0/what_are_the_security_concerns_with_unencrypted/
- https://hackviser.com/tactics/pentesting/services/winrm
---

# winrm-allows-unencrypted-traffic: WinRM Allows Unencrypted Traffic

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aY4INe8Hs_rmATzVXAYLF7CnBcWTPgOIOZgiR3YMfiElHdGDOBbn0mwVHw4hBtX3OkZ8rj00kwN6qBXXS-TIE9ad_9H0ugo6ULi7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WinRM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if Windows Remote Management (WinRM) is allowing unencrypted traffic, exposing sensitive data.

## PoC

```yaml
id: winrm-allows-unencrypted-traffic

info:
  name: WinRM Allows Unencrypted Traffic
  author: princechaddha
  severity: high
  description: Verifies if Windows Remote Management (WinRM) is allowing unencrypted traffic, exposing sensitive data.
  impact: |
    Allowing unencrypted traffic in WinRM can expose sensitive information to attackers.
  remediation: |
    Configure WinRM to require encrypted traffic by setting `AllowUnencrypted` to `False`.
  tags: winrm,unencrypted,traffic,code,windows-audit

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
      (Get-Item WSMan:\localhost\Service).AllowUnencrypted

    matchers:
      - type: word
        words:
          - "True"
# digest: 4a0a00473045022100feb80bd5b415c4356da922755674bb947368f9fb4fde47193bf031f4a04ac85f0220424e360d75059ab517b3bee14a5b7105adf5e6a4c1d7c437134a9aff12414f56:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_winrm-allows-unencrypted-traffic-winrm-allows-unencrypted-traffic.yaml`](../../pocs/2025/2025_winrm-allows-unencrypted-traffic-winrm-allows-unencrypted-traffic.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-allows-unencrypted-traffic.yaml
- https://devblogs.microsoft.com/powershell/compromising-yourself-with-winrms-allowunencrypted-true/
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-05-23/finding/V-205817
- https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-remotemanagement
- https://stackoverflow.com/questions/1469791/powershell-v2-remoting-how-do-you-enable-unencrypted-traffic
- https://serverfault.com/questions/1053340/winrm-basic-authentication-issue-unencrypted-traffic-is-currently-disabled-i
- https://www.tenable.com/audits/items/MSCT_Windows_10_1809_v1.0.0.audit:ce31ec4284461b3beb9c60a4a2aee267
- https://www.reddit.com/r/AskNetsec/comments/2tfzk0/what_are_the_security_concerns_with_unencrypted/
- https://hackviser.com/tactics/pentesting/services/winrm
