---
title: 'smb-v1-enabled: SMB v1 Protocol Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: smb v1
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/smb-v1-enabled.yaml
biupoc_url: https://poc.biu.life/ti/GtKQ35RxP95sNVxLemeqZU6jddMl1a6OV_dRLqjqE1Sg_IQPTASScRzOOfTvt1cggW6l9Ws1CnExaCw
references:
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3
- https://www.ninjaone.com/blog/enable-or-disable-smb1-file-sharing-protocol/
- https://www.tenable.com/plugins/nessus/97086
- https://www.syxsense.com/syxsense-securityarticles/windows_configuration/syx-1009-10059.html
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/smbv1-not-installed-by-default-in-windows
- https://www.tenable.com/plugins/nessus/96982
- https://techcommunity.microsoft.com/blog/filecab/stop-using-smb1/425858
- https://calcomsoftware.com/disable-hardening-smbv1/
- https://www.ionos.com/digitalguide/server/configuration/windows-smb/
- https://www.tenforums.com/tutorials/107605-enable-disable-smb1-file-sharing-protocol-windows.html
---

# smb-v1-enabled: SMB v1 Protocol Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GtKQ35RxP95sNVxLemeqZU6jddMl1a6OV_dRLqjqE1Sg_IQPTASScRzOOfTvt1cggW6l9Ws1CnExaCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smb v1
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects if SMB v1 protocol is enabled, which is vulnerable to numerous exploits.

## PoC

```yaml
id: smb-v1-enabled

info:
  name: SMB v1 Protocol Enabled
  author: princechaddha
  severity: critical
  description: Detects if SMB v1 protocol is enabled, which is vulnerable to numerous exploits.
  impact: |
    SMB v1 is vulnerable to multiple attacks, including the infamous WannaCry ransomware.
  remediation: |
    Disable SMB v1 protocol to enhance the security of your system.
  tags: windows,smb,network,protocol,code,windows-audit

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
      (Get-SmbServerConfiguration).EnableSMB1Protocol

    matchers:
      - type: word
        words:
          - "True"
# digest: 4b0a00483046022100ec7a4d00dca9aaec04dacb6360a1e4ac43cd5bf12d5220fe3e0cfd2834420732022100e753ea5c51bb82e13a24d65e62a730ff489be81c01baa544b0d1cc9813ed1634:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smb-v1-enabled-smb-v1-protocol-enabled.yaml`](../../pocs/2025/2025_smb-v1-enabled-smb-v1-protocol-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/smb-v1-enabled.yaml
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3
- https://www.ninjaone.com/blog/enable-or-disable-smb1-file-sharing-protocol/
- https://www.tenable.com/plugins/nessus/97086
- https://www.syxsense.com/syxsense-securityarticles/windows_configuration/syx-1009-10059.html
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/smbv1-not-installed-by-default-in-windows
- https://www.tenable.com/plugins/nessus/96982
- https://techcommunity.microsoft.com/blog/filecab/stop-using-smb1/425858
- https://calcomsoftware.com/disable-hardening-smbv1/
- https://www.ionos.com/digitalguide/server/configuration/windows-smb/
- https://www.tenforums.com/tutorials/107605-enable-disable-smb1-file-sharing-protocol-windows.html
