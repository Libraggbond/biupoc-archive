---
title: 'secure-boot-disabled: Secure Boot Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Secure Boot Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/secure-boot-disabled.yaml
biupoc_url: https://poc.biu.life/ti/_2S-6oZCVHY_4P2JWeo8U9ssjA0bZmKmLsslVfCslqK0hQv96iaXSZOuwHILPqxWpZGUxlnK1RABkxT7
references:
- https://superuser.com/questions/1027781/secure-boot-state-is-off-although-it-is-turned-on-in-uefi-firmware-settings
- https://www.elevenforum.com/t/secure-boot-enabled-in-bios-but-not-on.38219/
- https://support.microsoft.com/en-us/windows/windows-11-and-secure-boot-a8ff1202-c0d9-42f5-940f-843abef64fad
- https://www.asus.com/support/faq/1049829/
- https://www.reddit.com/r/gigabyte/comments/ql5z7x/secure_boot_enabled_but_not_active_for_windows_11/
- https://learn.microsoft.com/en-us/answers/questions/3843242/secure-boot-status-is-disabled-even-though-secure
- https://www.diskpart.com/articles/secure-boot-enabled-but-not-active-1503-rc.html
- https://www.youtube.com/watch?v=I65j7U6mMDw
- https://www.youtube.com/watch?v=JHcDEyfAad4
---

# secure-boot-disabled: Secure Boot Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_2S-6oZCVHY_4P2JWeo8U9ssjA0bZmKmLsslVfCslqK0hQv96iaXSZOuwHILPqxWpZGUxlnK1RABkxT7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Secure Boot Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if Secure Boot is disabled, increasing the risk of rootkit infections.

## PoC

```yaml
id: secure-boot-disabled

info:
  name: Secure Boot Not Enabled
  author: princechaddha
  severity: high
  description: Verifies if Secure Boot is disabled, increasing the risk of rootkit infections.
  impact: |
    Secure Boot prevents unauthorized bootloaders and operating systems from running, protecting against rootkits.
  remediation: |
    Enable Secure Boot in the BIOS to prevent rootkit infections.
  tags: secure-boot,uefi,code,windows-audit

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
      Confirm-SecureBootUEFI

    matchers:
      - type: word
        words:
          - "False"
# digest: 4b0a004830460221008579d5eefd737dd9a45048fa89644b4c0460e9e4f24d5e95d7d58424b83ef8970221008d56af855afdf06388235c5f4dbc319c084e3dd591bbe565fafe67912739cbf3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_secure-boot-disabled-secure-boot-not-enabled.yaml`](../../pocs/2025/2025_secure-boot-disabled-secure-boot-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/secure-boot-disabled.yaml
- https://superuser.com/questions/1027781/secure-boot-state-is-off-although-it-is-turned-on-in-uefi-firmware-settings
- https://www.elevenforum.com/t/secure-boot-enabled-in-bios-but-not-on.38219/
- https://support.microsoft.com/en-us/windows/windows-11-and-secure-boot-a8ff1202-c0d9-42f5-940f-843abef64fad
- https://www.asus.com/support/faq/1049829/
- https://www.reddit.com/r/gigabyte/comments/ql5z7x/secure_boot_enabled_but_not_active_for_windows_11/
- https://learn.microsoft.com/en-us/answers/questions/3843242/secure-boot-status-is-disabled-even-though-secure
- https://www.diskpart.com/articles/secure-boot-enabled-but-not-active-1503-rc.html
- https://www.youtube.com/watch?v=I65j7U6mMDw
- https://www.youtube.com/watch?v=JHcDEyfAad4
