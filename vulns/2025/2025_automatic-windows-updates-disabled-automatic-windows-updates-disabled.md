---
title: 'automatic-windows-updates-disabled: Automatic Windows Updates Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Automatic Windows Updates Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/automatic-windows-updates-disabled.yaml
biupoc_url: https://poc.biu.life/ti/DwbnuBztXkx0XcPC1K48byzLM-6Pfv1ZrKtPRNP1WvV_6XpTGocvctuJVMPMWR8Z_BQn-p2cOsCKU3FWM9Koel8AhXEMuozcS7Uj
references:
- https://learn.microsoft.com/en-us/answers/questions/3922938/how-can-i-stop-windows-from-automatically-updating
- https://www.reddit.com/r/Windows10/comments/1e5mysg/i_hate_windows_auto_updates_can_i_disable_them/
- https://www.youtube.com/watch?v=9OW5Dy4uYqk
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/unexpected-automatic-update-when-disabled-by-group-policy
- https://community.spiceworks.com/t/windows-10-keeps-updating-even-when-disabled/814532
- https://www.tenforums.com/tutorials/8013-enable-disable-windows-update-automatic-updates-windows-10-a-76.html
- https://www.dell.com/support/kbdoc/en-in/000194492/how-to-stop-windows-updates-from-downloading-and-installing
- https://www.ninjaone.com/blog/4-ways-to-disable-windows-updates/
- https://www.elevenforum.com/t/how-to-stop-windows-auto-updates.14669/
- https://rmm.datto.com/help/de/Content/Troubleshooting/TechnicalInformation/KB360021628031.htm
- https://github.com/tsgrgo/windows-update-disabler
- https://www.action1.com/blog/how-to-stop-windows-11-update/
---

# automatic-windows-updates-disabled: Automatic Windows Updates Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DwbnuBztXkx0XcPC1K48byzLM-6Pfv1ZrKtPRNP1WvV_6XpTGocvctuJVMPMWR8Z_BQn-p2cOsCKU3FWM9Koel8AhXEMuozcS7Uj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Automatic Windows Updates Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if automatic Windows Updates are disabled.

## PoC

```yaml
id: automatic-windows-updates-disabled

info:
  name: Automatic Windows Updates Disabled
  author: princechaddha
  severity: medium
  description: Checks if automatic Windows Updates are disabled.
  impact: |
    Without regular updates, systems may miss important security patches.
  remediation: |
    Enable automatic Windows Updates to ensure timely updates for system security.
  tags: windows,updates,disabled,windows-audit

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
      Get-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU" -Name NoAutoUpdate | Select-Object -ExpandProperty NoAutoUpdate

    matchers:
      - type: word
        words:
          - "1"
# digest: 4a0a004730450221008cc4da04f1ea55e65589a1e1bb1128afa9de9420895ea356dec2058acb4f5d140220382a97ce89a7bcbba94873c8f20f746d158bdc6315e45820ca1e1ee2ebe8fdd8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_automatic-windows-updates-disabled-automatic-windows-updates-disabled.yaml`](../../pocs/2025/2025_automatic-windows-updates-disabled-automatic-windows-updates-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/automatic-windows-updates-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/3922938/how-can-i-stop-windows-from-automatically-updating
- https://www.reddit.com/r/Windows10/comments/1e5mysg/i_hate_windows_auto_updates_can_i_disable_them/
- https://www.youtube.com/watch?v=9OW5Dy4uYqk
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/unexpected-automatic-update-when-disabled-by-group-policy
- https://community.spiceworks.com/t/windows-10-keeps-updating-even-when-disabled/814532
- https://www.tenforums.com/tutorials/8013-enable-disable-windows-update-automatic-updates-windows-10-a-76.html
- https://www.dell.com/support/kbdoc/en-in/000194492/how-to-stop-windows-updates-from-downloading-and-installing
- https://www.ninjaone.com/blog/4-ways-to-disable-windows-updates/
- https://www.elevenforum.com/t/how-to-stop-windows-auto-updates.14669/
- https://rmm.datto.com/help/de/Content/Troubleshooting/TechnicalInformation/KB360021628031.htm
- https://github.com/tsgrgo/windows-update-disabler
- https://www.action1.com/blog/how-to-stop-windows-11-update/
