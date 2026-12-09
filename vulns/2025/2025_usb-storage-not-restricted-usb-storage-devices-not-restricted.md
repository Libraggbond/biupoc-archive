---
title: 'usb-storage-not-restricted: USB Storage Devices Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: usb-storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/usb-storage-not-restricted.yaml
biupoc_url: https://poc.biu.life/ti/CcvMqHhRz-aAgkbi6VbxqpTNc2sMzwDuh8XSsmlS1hsSSuqaKHAWHOijoBdUGlZaDCXyKqT5kypmO-fJDWX5YIxFEOb2pjQz_Ise
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/intune/device-configuration/settings-catalog/restrict-usb
- https://support.microsoft.com/en-us/topic/how-can-i-prevent-users-from-connecting-to-a-usb-storage-device-460ef516-8ac8-07af-e90b-0d9ac55bcd4d
- https://security.stackexchange.com/questions/272827/methods-to-bypass-windows-security-policy-all-removable-storage-classes-deny
- https://www.elevenforum.com/t/unable-to-disable-usb-mass-storage-using-windows-policies-or-registry-keys.30423/
- https://superuser.com/questions/1745570/my-pc-cant-write-to-any-usb-external-storage-device-but-can-write-to-my-phone-s
- https://www.reddit.com/r/Intune/comments/yes092/flashdrive_getting_through_my_usb_block_policy_on/
- https://community.spiceworks.com/t/need-to-limit-usb-storage-access-to-specific-devices/734099
---

# usb-storage-not-restricted: USB Storage Devices Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CcvMqHhRz-aAgkbi6VbxqpTNc2sMzwDuh8XSsmlS1hsSSuqaKHAWHOijoBdUGlZaDCXyKqT5kypmO-fJDWX5YIxFEOb2pjQz_Ise) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：usb-storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if USB storage devices are allowed, potentially introducing security risks through external devices.

## PoC

```yaml
id: usb-storage-not-restricted

info:
  name: USB Storage Devices Not Restricted
  author: princechaddha
  severity: medium
  description: Checks if USB storage devices are allowed, potentially introducing security risks through external devices.
  impact: |
    Allowing unrestricted USB storage access increases the risk of data exfiltration or malware introduction via external devices.
  remediation: |
    Restrict the use of USB storage devices to protect the system from external threats.
  tags: windows,usb,storage,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\USBSTOR' -Name 'Start'

    matchers:
      - type: word
        words:
          - "Start        : 4"
# digest: 490a00463044022037141ee14d19a1478cef9c5524525a2161230c3d7f40304c08f2818b8d99b7300220664185ef545ed01934051ae565ff212bfaea34c83af057872ef316a3b00de439:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_usb-storage-not-restricted-usb-storage-devices-not-restricted.yaml`](../../pocs/2025/2025_usb-storage-not-restricted-usb-storage-devices-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/usb-storage-not-restricted.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/intune/device-configuration/settings-catalog/restrict-usb
- https://support.microsoft.com/en-us/topic/how-can-i-prevent-users-from-connecting-to-a-usb-storage-device-460ef516-8ac8-07af-e90b-0d9ac55bcd4d
- https://security.stackexchange.com/questions/272827/methods-to-bypass-windows-security-policy-all-removable-storage-classes-deny
- https://www.elevenforum.com/t/unable-to-disable-usb-mass-storage-using-windows-policies-or-registry-keys.30423/
- https://superuser.com/questions/1745570/my-pc-cant-write-to-any-usb-external-storage-device-but-can-write-to-my-phone-s
- https://www.reddit.com/r/Intune/comments/yes092/flashdrive_getting_through_my_usb_block_policy_on/
- https://community.spiceworks.com/t/need-to-limit-usb-storage-access-to-specific-devices/734099
