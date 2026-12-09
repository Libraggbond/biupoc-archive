---
title: 'autorun-scripts-startup-folder: Autorun Scripts in Startup Folder'
cve: ''
severity: 中危
type: ''
vendor: ''
product: autorun scripts startup folder
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/autorun-scripts-startup-folder.yaml
biupoc_url: https://poc.biu.life/ti/Rzyr0QBQUVoWm1FuzFxHhns8hQTqywmOmr9IJLx8-ceoZeEN5eCs_h7_sh83rOhXDng7-trzgrOnRu3GQxkSIFWU8RJcDKyr
references:
- https://itnext.io/how-to-run-your-scripts-on-startup-in-windows-8ae62a625f6c
- https://superuser.com/questions/954950/run-a-script-on-start-up-on-windows-10
- https://support.microsoft.com/en-us/windows/configure-startup-applications-in-windows-115a420a-0bff-4a6f-90e0-1934c844e473
- https://andrewpwheeler.com/2022/12/24/startup-scripts-on-windows/
- https://nolongerset.com/windows-startup-folder/
- https://www.system-rescue.org/manual/Run_your_own_scripts_with_autorun/
- https://edulab.unitn.it/tecnici/location-of-the-startup-folder-in-windows-10-8/
- https://www.elevenforum.com/t/add-app-to-run-automatically-at-startup-in-windows-11.6079/
- https://community.spiceworks.com/t/all-users-startup-folder-run-command/647959
---

# autorun-scripts-startup-folder: Autorun Scripts in Startup Folder

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rzyr0QBQUVoWm1FuzFxHhns8hQTqywmOmr9IJLx8-ceoZeEN5eCs_h7_sh83rOhXDng7-trzgrOnRu3GQxkSIFWU8RJcDKyr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：autorun scripts startup folder
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detect unauthorized scripts or executables in startup folders.

## PoC

```yaml
id: autorun-scripts-startup-folder

info:
  name: Autorun Scripts in Startup Folder
  author: princechaddha
  severity: medium
  description: Detect unauthorized scripts or executables in startup folders.
  impact: |
    Unauthorized scripts or executables can lead to the execution of malicious software during system startup.
  remediation: |
    Remove any unauthorized scripts or executables from the startup folder and implement security policies to restrict future unauthorized additions.
  tags: windows,startup,autorun,code,windows-audit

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
      Get-ChildItem -Path "$env:ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp"

    matchers:
      - type: word
        words:
          - ".exe"
          - ".ps1"
# digest: 490a004630440220020df35676350192ecbe812b34b37ae24c5fa4ab43df5ecb0289c9e5ea25dfb902204ee1fd2b3a55297897318f68a131c7fdaa5f814c73e4f2359217201b562cb2ea:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_autorun-scripts-startup-folder-autorun-scripts-in-startup-folder.yaml`](../../pocs/2025/2025_autorun-scripts-startup-folder-autorun-scripts-in-startup-folder.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/autorun-scripts-startup-folder.yaml
- https://itnext.io/how-to-run-your-scripts-on-startup-in-windows-8ae62a625f6c
- https://superuser.com/questions/954950/run-a-script-on-start-up-on-windows-10
- https://support.microsoft.com/en-us/windows/configure-startup-applications-in-windows-115a420a-0bff-4a6f-90e0-1934c844e473
- https://andrewpwheeler.com/2022/12/24/startup-scripts-on-windows/
- https://nolongerset.com/windows-startup-folder/
- https://www.system-rescue.org/manual/Run_your_own_scripts_with_autorun/
- https://edulab.unitn.it/tecnici/location-of-the-startup-folder-in-windows-10-8/
- https://www.elevenforum.com/t/add-app-to-run-automatically-at-startup-in-windows-11.6079/
- https://community.spiceworks.com/t/all-users-startup-folder-run-command/647959
