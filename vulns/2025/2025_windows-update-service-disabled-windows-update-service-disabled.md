---
title: 'windows-update-service-disabled: Windows Update Service Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Windows Update
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-update-service-disabled.yaml
biupoc_url: https://poc.biu.life/ti/gcimuGrAsC9vVJtKIpdfZt3U3bqkyu9KzdO1P2PTreWDmDm-6LhwXCP9aPLHrvJrUsxafMyERYpzMs422SCPZgOz_AGFtzGO
references:
- https://learn.microsoft.com/en-us/answers/questions/3197921/windows-update-stuck-on-disabled
- https://www.youtube.com/watch?v=GeNYHxderGI
- https://www.reddit.com/r/WindowsHelp/comments/11lm5u7/windows_update_service_is_permanently_disabled/
- https://www.askwoody.com/forums/topic/windows-update-service-disabled/
- https://forums.tomshardware.com/threads/windows-update-disabled.3664443/
- https://www.manageengine.com/products/desktop-central/windows-update-service-disabled.html
- https://support.avigilon.com/s/article/ACC-How-to-Enable-Windows-Update-Service
- https://www.justanswer.com/computer/1n9tb-windows-update-service-disabled-cannot-start-it.html
- https://www.bleepingcomputer.com/forums/t/682418/windows-update-service-disabled-every-time-i-start-computer/
- https://www.drivereasy.com/knowledge/windows-update-service-not-running-solved/
- https://learn.microsoft.com/en-us/answers/questions/3735811/windows-update-service-disables-itself
- https://www.tenforums.com/windows-updates-activation/113987-windows-update-service-disabled-cannot-enable.html
---

# windows-update-service-disabled: Windows Update Service Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gcimuGrAsC9vVJtKIpdfZt3U3bqkyu9KzdO1P2PTreWDmDm-6LhwXCP9aPLHrvJrUsxafMyERYpzMs422SCPZgOz_AGFtzGO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Windows Update
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the Windows Update service is disabled.

## PoC

```yaml
id: windows-update-service-disabled

info:
  name: Windows Update Service Disabled
  author: princechaddha
  severity: high
  description: Checks if the Windows Update service is disabled.
  impact: |
    Disabling Windows Update prevents the system from receiving important security patches, leaving it vulnerable.
  remediation: |
    Ensure that the Windows Update service is enabled and configured properly.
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
      (Get-Service -Name wuauserv).Status

    matchers:
      - type: word
        words:
          - "Stopped"
# digest: 4b0a0048304602210085d5d3a48b8d5b35d25ccd267aae53d1cc98c7b6517c67b6821f25964cadf6c9022100dcfd90ea896b51a5abfa1f4a7c67fbc796059c2f0862ae5f43944bc1a90a68f6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-update-service-disabled-windows-update-service-disabled.yaml`](../../pocs/2025/2025_windows-update-service-disabled-windows-update-service-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-update-service-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/3197921/windows-update-stuck-on-disabled
- https://www.youtube.com/watch?v=GeNYHxderGI
- https://www.reddit.com/r/WindowsHelp/comments/11lm5u7/windows_update_service_is_permanently_disabled/
- https://www.askwoody.com/forums/topic/windows-update-service-disabled/
- https://forums.tomshardware.com/threads/windows-update-disabled.3664443/
- https://www.manageengine.com/products/desktop-central/windows-update-service-disabled.html
- https://support.avigilon.com/s/article/ACC-How-to-Enable-Windows-Update-Service
- https://www.justanswer.com/computer/1n9tb-windows-update-service-disabled-cannot-start-it.html
- https://www.bleepingcomputer.com/forums/t/682418/windows-update-service-disabled-every-time-i-start-computer/
- https://www.drivereasy.com/knowledge/windows-update-service-not-running-solved/
- https://learn.microsoft.com/en-us/answers/questions/3735811/windows-update-service-disables-itself
- https://www.tenforums.com/windows-updates-activation/113987-windows-update-service-disabled-cannot-enable.html
