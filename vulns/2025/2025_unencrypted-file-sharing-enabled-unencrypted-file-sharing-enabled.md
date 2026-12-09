---
title: 'unencrypted-file-sharing-enabled: Unencrypted File Sharing Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Unencrypted File Sharing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/unencrypted-file-sharing-enabled.yaml
biupoc_url: https://poc.biu.life/ti/91svjshgjq8O8z3irtmuHLUPY_cKfHDgUQzfHa6Mb-m4Ltdxd5UBJ_jYMhJJOxpXMTcw2sx_nQzD4K2naTaHS0mFRxDPaPTfzg
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://www.reddit.com/r/iOSProgramming/comments/f7g9q8/is_there_a_way_to_get_my_files_out_of_an_app_that/
- https://support.imazing.com/hc/en-us/articles/206140907-iOS-8-3-File-Sharing
- https://blog.elcomsoft.com/2018/02/get-ios-shared-files-without-a-jailbreak/
- https://stackoverflow.com/questions/6029916/how-to-enable-file-sharing-for-my-app
---

# unencrypted-file-sharing-enabled: Unencrypted File Sharing Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/91svjshgjq8O8z3irtmuHLUPY_cKfHDgUQzfHa6Mb-m4Ltdxd5UBJ_jYMhJJOxpXMTcw2sx_nQzD4K2naTaHS0mFRxDPaPTfzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Unencrypted File Sharing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if file sharing is enabled without encryption.

## PoC

```yaml
id: unencrypted-file-sharing-enabled

info:
  name: Unencrypted File Sharing Enabled
  author: princechaddha
  severity: medium
  description: Checks if file sharing is enabled without encryption.
  impact: |
    Unencrypted file sharing exposes sensitive data to interception, leading to potential data breaches.
  remediation: |
    Enable encryption for file sharing to ensure the confidentiality and integrity of shared files.
  tags: windows,file-sharing,encryption,code,windows-audit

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
      (Get-SmbServerConfiguration).EncryptData

    matchers:
      - type: word
        words:
          - "False"
# digest: 4a0a0047304502207b08bd8e3e302c5c2d8b88d9a3261f48c16068e07ca051d48ce5a5ccb3252814022100ae790a3ff45aead896d20fb3d7c18c8b1b1180c100738410afca381386e335a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unencrypted-file-sharing-enabled-unencrypted-file-sharing-enabled.yaml`](../../pocs/2025/2025_unencrypted-file-sharing-enabled-unencrypted-file-sharing-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/unencrypted-file-sharing-enabled.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.reddit.com/r/iOSProgramming/comments/f7g9q8/is_there_a_way_to_get_my_files_out_of_an_app_that/
- https://support.imazing.com/hc/en-us/articles/206140907-iOS-8-3-File-Sharing
- https://blog.elcomsoft.com/2018/02/get-ios-shared-files-without-a-jailbreak/
- https://stackoverflow.com/questions/6029916/how-to-enable-file-sharing-for-my-app
