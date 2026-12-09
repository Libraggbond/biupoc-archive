---
title: 'sticky-keys-enabled-login: Sticky Keys Enabled at Login Screen'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/sticky-keys-enabled-login.yaml
biupoc_url: https://poc.biu.life/ti/aYoJrY71UH_gQtyS-dkuHqStwP7hv81BxfA0eAvkEqFm04lGF8maoSqXp62FXD5sBR95FfRlm8VbAUAlCGSkKdE2XEdwen0IEFvl
references:
- https://www.reddit.com/r/WindowsHelp/comments/1jyc7fa/i_cant_log_in_my_pc_because_sticky_keys_is_turned/
- https://superuser.com/questions/1599405/i-left-sticky-keys-on-and-shut-off-my-windows-10-laptop-and-now-my-password-does
- https://www.twingate.com/blog/glossary/sticky%20keys%20exploit
- https://learn.microsoft.com/en-us/answers/questions/3851530/how-do-i-turn-off-sticky-keys-from-lockscreen
- https://www.bltt.org/quicktips/totw_stickylogon.htm
- https://community.spiceworks.com/t/enable-sticky-keys-on-boot/741316
- https://blog.duklabs.com/disabling-stickykeys-for-good/
- https://www.techtarget.com/searchsecurity/feature/Ethical-hacking-How-to-conduct-a-Sticky-Keys-hack
- https://nuclei-templates.com/vulnerability/dast/
---

# sticky-keys-enabled-login: Sticky Keys Enabled at Login Screen

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aYoJrY71UH_gQtyS-dkuHqStwP7hv81BxfA0eAvkEqFm04lGF8maoSqXp62FXD5sBR95FfRlm8VbAUAlCGSkKdE2XEdwen0IEFvl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verify if Sticky Keys are enabled before login, which can be exploited for unauthorized access.

## PoC

```yaml
id: sticky-keys-enabled-login

info:
  name: Sticky Keys Enabled at Login Screen
  author: princechaddha
  severity: high
  description: Verify if Sticky Keys are enabled before login, which can be exploited for unauthorized access.
  impact: |
    An attacker may abuse Sticky Keys to gain unauthorized access by replacing system binaries.
  remediation: |
    Disable Sticky Keys before login or implement a more secure method to prevent misuse.
  tags: windows,sticky-keys,login,code,windows-audit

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
      Test-Path -Path "C:\Windows\System32\sethc.exe"

    matchers:
      - type: word
        words:
          - "True"
# digest: 4a0a0047304502202e1b5b89aef347e8db4a66d30b5b75c75456a08ed94acfea4b0b51e18019645a022100c43e9d3b78235b0868044fe630a3266f209ea4ae2d335162bcfaa6eb1678bc86:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sticky-keys-enabled-login-sticky-keys-enabled-at-login-screen.yaml`](../../pocs/2025/2025_sticky-keys-enabled-login-sticky-keys-enabled-at-login-screen.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/sticky-keys-enabled-login.yaml
- https://www.reddit.com/r/WindowsHelp/comments/1jyc7fa/i_cant_log_in_my_pc_because_sticky_keys_is_turned/
- https://superuser.com/questions/1599405/i-left-sticky-keys-on-and-shut-off-my-windows-10-laptop-and-now-my-password-does
- https://www.twingate.com/blog/glossary/sticky%20keys%20exploit
- https://learn.microsoft.com/en-us/answers/questions/3851530/how-do-i-turn-off-sticky-keys-from-lockscreen
- https://www.bltt.org/quicktips/totw_stickylogon.htm
- https://community.spiceworks.com/t/enable-sticky-keys-on-boot/741316
- https://blog.duklabs.com/disabling-stickykeys-for-good/
- https://www.techtarget.com/searchsecurity/feature/Ethical-hacking-How-to-conduct-a-Sticky-Keys-hack
- https://nuclei-templates.com/vulnerability/dast/
