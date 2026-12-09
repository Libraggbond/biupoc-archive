---
title: 'autoplay-removable-media-enabled: AutoPlay Enabled for Removable Media'
cve: ''
severity: 中危
type: ''
vendor: ''
product: AutoPlay Enabled for Removable Media
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/autoplay-removable-media-enabled.yaml
biupoc_url: https://poc.biu.life/ti/FPXnAahHogDbOx-BoGI_Ol5NQNipouGoy-lGU4fkmJ10T11akfZVkkF8Q09nckHg2056X_y_AXPmndkxlCRTdtLpvY_d8TgP-d9n4IQ
references:
- https://techcommunity.microsoft.com/discussions/windows11/how-to-enable--disable-autoplay-on-windows-11/2764768
- https://www.dell.com/support/kbdoc/en-us/000149037/how-to-enable-disable-auto-play-in-cd-dvd-drives-and-removable-drives
- https://sites.google.com/site/helpwithpcssite/autoplay---enable-or-disable-for-non-volume-devices
- https://support.lenovo.com/hk/en/solutions/ht502955-how-to-enable-or-disable-autoplay-in-windows-10
- https://community.acer.com/en/kb/articles/15692-how-to-enable-or-disable-autoplay-for-all-media-and-devices-in-windows-11
- https://m.majorgeeks.com/content/page/turn_autoplay_on_or_off.html
- https://www.tenforums.com/tutorials/101962-enable-disable-autoplay-all-drives-windows.html
- https://www.windowscentral.com/how-configure-autoplay-windows-10
- https://www.elevenforum.com/t/enable-or-disable-autoplay-for-all-drives-in-windows-11.3169/
- https://www.webnots.com/4-ways-to-manage-autoplay-in-windows-11/
---

# autoplay-removable-media-enabled: AutoPlay Enabled for Removable Media

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FPXnAahHogDbOx-BoGI_Ol5NQNipouGoy-lGU4fkmJ10T11akfZVkkF8Q09nckHg2056X_y_AXPmndkxlCRTdtLpvY_d8TgP-d9n4IQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：AutoPlay Enabled for Removable Media
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if AutoPlay is enabled for removable media, which can automatically execute malicious software.

## PoC

```yaml
id: autoplay-removable-media-enabled

info:
  name: AutoPlay Enabled for Removable Media
  author: princechaddha
  severity: medium
  description: Checks if AutoPlay is enabled for removable media, which can automatically execute malicious software.
  impact: |
    Enabling AutoPlay may allow the automatic execution of malware from external devices, increasing the attack surface.
  remediation: |
    Disable AutoPlay for all removable media to mitigate potential security threats.
  tags: windows,autoplay,removable-media,code,windows-audit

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
      Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\AutoplayHandlers' -Name 'DisableAutoplay'

    matchers:
      - type: word
        words:
          - "DisableAutoplay : 0"
# digest: 4a0a00473045022100947f6dea98ccb89cabb2f070d43377c6b37010ff0d726546ed164bb2f38b5cea022025d13b95c10e846ef4c0d02ca47d01d48d6fac5cb7beb41e6d46e33111e4c411:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_autoplay-removable-media-enabled-autoplay-enabled-for-removable-media.yaml`](../../pocs/2025/2025_autoplay-removable-media-enabled-autoplay-enabled-for-removable-media.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/autoplay-removable-media-enabled.yaml
- https://techcommunity.microsoft.com/discussions/windows11/how-to-enable--disable-autoplay-on-windows-11/2764768
- https://www.dell.com/support/kbdoc/en-us/000149037/how-to-enable-disable-auto-play-in-cd-dvd-drives-and-removable-drives
- https://sites.google.com/site/helpwithpcssite/autoplay---enable-or-disable-for-non-volume-devices
- https://support.lenovo.com/hk/en/solutions/ht502955-how-to-enable-or-disable-autoplay-in-windows-10
- https://community.acer.com/en/kb/articles/15692-how-to-enable-or-disable-autoplay-for-all-media-and-devices-in-windows-11
- https://m.majorgeeks.com/content/page/turn_autoplay_on_or_off.html
- https://www.tenforums.com/tutorials/101962-enable-disable-autoplay-all-drives-windows.html
- https://www.windowscentral.com/how-configure-autoplay-windows-10
- https://www.elevenforum.com/t/enable-or-disable-autoplay-for-all-drives-in-windows-11.3169/
- https://www.webnots.com/4-ways-to-manage-autoplay-in-windows-11/
