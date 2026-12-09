---
title: 'windows-active-desktop-enabled: Active Desktop Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-active-desktop-enabled.yaml
biupoc_url: https://poc.biu.life/ti/iJkNZmv5VS4Ae2aAYXGBaG1aH11prXOY6MwSGs6XHOlJfEcZV_f1EVNOeZUe5jvwIOgAWNmiwIK-aGnCUxve2JAn
references:
- https://en.wikipedia.org/wiki/Active_Desktop
- https://learn.microsoft.com/en-us/windows/win32/lwef/active-desktop-interface
- https://www.computerhope.com/issues/ch000593.htm
- https://101-computer-troubleshooting.blogspot.com/2009/09/active-desktop-enabledisable.html
- https://www.lenovo.com/us/en/glossary/active-desktops/
- https://github.com/torchgm/ActiveDesktopPlus
- https://www.manageengine.com/products/desktop-central/windows-configurations-active-desktop-restrictions-how-to.html
- https://flylib.com/books/en/3.229.1.28/1/
- https://yourstudent-gemini.fandom.com/wiki/Active_Desktop
- https://www.pcmag.com/encyclopedia/term/active-desktop
---

# windows-active-desktop-enabled: Active Desktop Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iJkNZmv5VS4Ae2aAYXGBaG1aH11prXOY6MwSGs6XHOlJfEcZV_f1EVNOeZUe5jvwIOgAWNmiwIK-aGnCUxve2JAn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Active Desktop is enabled, which can be exploited to deliver malicious content.

## PoC

```yaml
id: windows-active-desktop-enabled

info:
  name: Active Desktop Enabled
  author: princechaddha
  severity: medium
  description: Checks if Active Desktop is enabled, which can be exploited to deliver malicious content.
  impact: |
    Enabling Active Desktop allows attackers to inject malicious content or scripts.
  remediation: |
    Disable Active Desktop unless it's specifically required.
  tags: windows,active-desktop,security,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      if ((Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer' -Name 'NoActiveDesktop' -ErrorAction SilentlyContinue).NoActiveDesktop -eq 0) { Write-Output 'Active Desktop enabled'; }

    matchers:
      - type: word
        words:
          - "Active Desktop enabled"
# digest: 4b0a00483046022100dd7bd8214f67351b1f25da25ba78a12be98578f4226ecf715c03dbada396c81002210081f219e777b23470afed5bfc517e0da110eafa38c9ab9d6bf018757207d482c9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-active-desktop-enabled-active-desktop-enabled.yaml`](../../pocs/2025/2025_windows-active-desktop-enabled-active-desktop-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-active-desktop-enabled.yaml
- https://en.wikipedia.org/wiki/Active_Desktop
- https://learn.microsoft.com/en-us/windows/win32/lwef/active-desktop-interface
- https://www.computerhope.com/issues/ch000593.htm
- https://101-computer-troubleshooting.blogspot.com/2009/09/active-desktop-enabledisable.html
- https://www.lenovo.com/us/en/glossary/active-desktops/
- https://github.com/torchgm/ActiveDesktopPlus
- https://www.manageengine.com/products/desktop-central/windows-configurations-active-desktop-restrictions-how-to.html
- https://flylib.com/books/en/3.229.1.28/1/
- https://yourstudent-gemini.fandom.com/wiki/Active_Desktop
- https://www.pcmag.com/encyclopedia/term/active-desktop
