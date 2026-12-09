---
title: 'download-unsigned-activex-allowed: Download of Unsigned ActiveX Controls Allowed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Download Unsigned ActiveX Controls Allowed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/download-unsigned-activex-allowed.yaml
biupoc_url: https://poc.biu.life/ti/ZRBP-ut9sqNvwnn57xF_bngyWilsVxWAUcdY2nhwJgl_KWnwzRPNUle-wpaqzw_inv3zj4psJabRwPnyXS6RdAkcT_yau9OGJSFxRCY9a-wtj9GN2I2C
references:
- https://gpedit.tplant.com.au/en-us/policy/inetres/IZ_PolicyDownloadUnsignedActiveX_1/
- https://knowledge.digicert.com/solution/how-to-enable-activex-for-certificate-creation-with-internet-explorer-7-8-9-10
- https://www.tenable.com/audits/items/CIS_IE11_v1.0.0.audit:c32ef53ac90ea0f6c8d68acf6df04f54
- https://learn.microsoft.com/en-us/answers/questions/2654840/windows-rt-removed-download-signed-unsigned-active
- https://ardamis.com/2015/04/20/practical-administration-of-internet-explorer-activex-controls-using-group-policy/
- https://www.windows-security.org/2b193a009563a22b2c7a896ca3b6a589/download-unsigned-activex-controls
- https://gpedit.tplant.com.au/en-us/policy/inetres/IZ_PolicyDownloadUnsignedActiveX_2/
- https://www.tenable.com/audits/items/CIS_IE9_v1.0.0.audit:7c6ba7e7020118ad8c629fffb0e3bf1a
---

# download-unsigned-activex-allowed: Download of Unsigned ActiveX Controls Allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZRBP-ut9sqNvwnn57xF_bngyWilsVxWAUcdY2nhwJgl_KWnwzRPNUle-wpaqzw_inv3zj4psJabRwPnyXS6RdAkcT_yau9OGJSFxRCY9a-wtj9GN2I2C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Download Unsigned ActiveX Controls Allowed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if the system allows downloading and installing unsigned ActiveX controls.

## PoC

```yaml
id: download-unsigned-activex-allowed

info:
  name: Download of Unsigned ActiveX Controls Allowed
  author: princechaddha
  severity: high
  description: Verifies if the system allows downloading and installing unsigned ActiveX controls.
  impact: |
    Allowing unsigned ActiveX controls can lead to the execution of malicious code.
  remediation: |
    Disable the download and installation of unsigned ActiveX controls.
  tags: activex,code-signing,code,windows-audit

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
      $prop = Get-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings\Zones\0' -Name '1004' -ErrorAction SilentlyContinue; if ($null -eq $prop.'1004') { "Property '1004' does not exist" } else { $prop.'1004' }

    matchers:
      - type: word
        words:
          - "1004=0"
# digest: 4b0a004830460221008239ff4938ea80b7ea56a693c559e3dc2a36fccd79620ed5e1d1f11616b37285022100e25aabca0a58cda005cfe359b88d5932b11ecc0ae1cb5a85eb8b30094a6ca1da:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_download-unsigned-activex-allowed-download-of-unsigned-activex-controls-allowed.yaml`](../../pocs/2025/2025_download-unsigned-activex-allowed-download-of-unsigned-activex-controls-allowed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/download-unsigned-activex-allowed.yaml
- https://gpedit.tplant.com.au/en-us/policy/inetres/IZ_PolicyDownloadUnsignedActiveX_1/
- https://knowledge.digicert.com/solution/how-to-enable-activex-for-certificate-creation-with-internet-explorer-7-8-9-10
- https://www.tenable.com/audits/items/CIS_IE11_v1.0.0.audit:c32ef53ac90ea0f6c8d68acf6df04f54
- https://learn.microsoft.com/en-us/answers/questions/2654840/windows-rt-removed-download-signed-unsigned-active
- https://ardamis.com/2015/04/20/practical-administration-of-internet-explorer-activex-controls-using-group-policy/
- https://www.windows-security.org/2b193a009563a22b2c7a896ca3b6a589/download-unsigned-activex-controls
- https://gpedit.tplant.com.au/en-us/policy/inetres/IZ_PolicyDownloadUnsignedActiveX_2/
- https://www.tenable.com/audits/items/CIS_IE9_v1.0.0.audit:7c6ba7e7020118ad8c629fffb0e3bf1a
