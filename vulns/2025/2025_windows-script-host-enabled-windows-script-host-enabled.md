---
title: 'windows-script-host-enabled: Windows Script Host Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: windows-script-host-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-script-host-enabled.yaml
biupoc_url: https://poc.biu.life/ti/d_JBk42QA1G8IJxGi1ijCIdnK92FDfM_UXFPQhf1I5XV3HwobUT51U-v1Hrgxg8LgzS8ZkSM-_rvXMSP7wQFv5JmRw
references:
- https://www.veeam.com/kb4699
- https://stackoverflow.com/questions/76478962/how-to-enable-your-windows-script-host-through-registry-editor
- https://learn.microsoft.com/en-us/answers/questions/2834412/enable-windows-script-host
- https://en.wikipedia.org/wiki/Windows_Script_Host
- https://stackoverflow.com/questions/58746837/how-to-enabled-windows-script-host
- https://www.f-secure.com/us-en/articles/how-to-disable-windows-script-host
- https://smallbusiness.chron.com/enable-windows-script-host-55582.html
- https://www.computerhope.com/issues/ch001788.htm
- https://m.majorgeeks.com/content/page/how_to_fix_windows_script_host_access_is_disabled_on_this_machine.html
- https://www.usbfix.net/security/disable-windows-script-host/
---

# windows-script-host-enabled: Windows Script Host Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d_JBk42QA1G8IJxGi1ijCIdnK92FDfM_UXFPQhf1I5XV3HwobUT51U-v1Hrgxg8LgzS8ZkSM-_rvXMSP7wQFv5JmRw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：windows-script-host-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Windows Script Host is enabled, which can be used to run malicious scripts.

## PoC

```yaml
id: windows-script-host-enabled

info:
  name: Windows Script Host Enabled
  author: princechaddha
  severity: medium
  description: Checks if Windows Script Host is enabled, which can be used to run malicious scripts.
  impact: |
    Leaving Windows Script Host enabled may allow attackers to execute harmful scripts on the system.
  remediation: |
    Disable Windows Script Host by setting the Enabled registry key to 0.
  tags: windows,code,windows-audit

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
      $(Get-ItemProperty -Path 'HKLM:\Software\Microsoft\Windows Script Host\Settings' -Name 'Enabled' -ErrorAction SilentlyContinue).Enabled -eq 0

    matchers:
      - type: word
        words:
          - "True"
# digest: 4b0a00483046022100f48316de0eb77e78470671b48bef9b81163cba280687c8045528142a23cfffb00221009e6ab20d0ddbc60be6bf6268df348db3f0a852e9d23a28a615d75e3be85e2339:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-script-host-enabled-windows-script-host-enabled.yaml`](../../pocs/2025/2025_windows-script-host-enabled-windows-script-host-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-script-host-enabled.yaml
- https://www.veeam.com/kb4699
- https://stackoverflow.com/questions/76478962/how-to-enable-your-windows-script-host-through-registry-editor
- https://learn.microsoft.com/en-us/answers/questions/2834412/enable-windows-script-host
- https://en.wikipedia.org/wiki/Windows_Script_Host
- https://stackoverflow.com/questions/58746837/how-to-enabled-windows-script-host
- https://www.f-secure.com/us-en/articles/how-to-disable-windows-script-host
- https://smallbusiness.chron.com/enable-windows-script-host-55582.html
- https://www.computerhope.com/issues/ch001788.htm
- https://m.majorgeeks.com/content/page/how_to_fix_windows_script_host_access_is_disabled_on_this_machine.html
- https://www.usbfix.net/security/disable-windows-script-host/
