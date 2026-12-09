---
title: 'display-last-username-enabled: Do Not Display Last User Name Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: display-last-username-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/display-last-username-enabled.yaml
biupoc_url: https://poc.biu.life/ti/emJ2Y-e1beONqRK4PSVzOrc10m2VXA6GA5TDHtMcVn8IHq4XduUVYLjFENpbwE3bY1Ek3Axn4yWdSSq1rINI6qnDot4gTPCFo8ggZ6QKBhGG
references:
- https://learn.microsoft.com/en-us/answers/questions/345169/windows-10-show-the-last-user-only-while-login-(wo
- https://community.spiceworks.com/t/windows-don-t-display-last-login-user-name-via-gpo/745033
- https://www.alansiu.net/2015/04/17/dont-display-last-logged-in-user-at-login-screen-for-windows/
- https://www.tenable.com/audits/items/CIS_MS_Windows_11_Enterprise_Level_1_v1.0.0.audit:9b9f0e9b7140966ff4e18661cad92e0e
- https://www.reddit.com/r/sysadmin/comments/3gqa3m/windows_10_lock_screen/
- https://www.tenforums.com/user-accounts-family-safety/156936-lock-screen-not-showing-username.html
---

# display-last-username-enabled: Do Not Display Last User Name Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/emJ2Y-e1beONqRK4PSVzOrc10m2VXA6GA5TDHtMcVn8IHq4XduUVYLjFENpbwE3bY1Ek3Axn4yWdSSq1rINI6qnDot4gTPCFo8ggZ6QKBhGG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：display-last-username-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if the system displays the last logged-in username, which may aid unauthorized access attempts.

## PoC

```yaml
id: display-last-username-enabled

info:
  name: Do Not Display Last User Name Disabled
  author: princechaddha
  severity: medium
  description: Verifies if the system displays the last logged-in username, which may aid unauthorized access attempts.
  impact: |
    Displaying the last user name on the login screen can assist attackers in targeting accounts.
  remediation: |
    Enable the policy to hide the last logged-in username.
  tags: login,username,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' -Name 'DontDisplayLastUserName'

    matchers:
      - type: word
        words:
          - "0"
# digest: 4a0a0047304502203d4b16268980d52ea1eef5e0b031e08229d104330d98d9eacf2b577a4402ca7a02210098aeb19e8a84d84f6313df06f81d07d777f2ae9043cab3ca3cad6d499f1cab6d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_display-last-username-enabled-do-not-display-last-user-name-disabled.yaml`](../../pocs/2025/2025_display-last-username-enabled-do-not-display-last-user-name-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/display-last-username-enabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/345169/windows-10-show-the-last-user-only-while-login-(wo
- https://community.spiceworks.com/t/windows-don-t-display-last-login-user-name-via-gpo/745033
- https://www.alansiu.net/2015/04/17/dont-display-last-logged-in-user-at-login-screen-for-windows/
- https://www.tenable.com/audits/items/CIS_MS_Windows_11_Enterprise_Level_1_v1.0.0.audit:9b9f0e9b7140966ff4e18661cad92e0e
- https://www.reddit.com/r/sysadmin/comments/3gqa3m/windows_10_lock_screen/
- https://www.tenforums.com/user-accounts-family-safety/156936-lock-screen-not-showing-username.html
