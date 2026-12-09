---
title: 'lm-hash-storage-enabled: LM Hash Storage Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: lm-hash-storage-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/lm-hash-storage-enabled.yaml
biupoc_url: https://poc.biu.life/ti/KwWqzQBz7K6evBrg1kVkm_pS9fpoyPTgY2IFGGZwoqoamEMG9ZRmnF2vzb9dx7BfWOJGQ1LHPfYO96UZF-s
references: []
---

# lm-hash-storage-enabled: LM Hash Storage Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KwWqzQBz7K6evBrg1kVkm_pS9fpoyPTgY2IFGGZwoqoamEMG9ZRmnF2vzb9dx7BfWOJGQ1LHPfYO96UZF-s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：lm-hash-storage-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if LM hashes are stored, which is an insecure practice.

## PoC

```yaml
id: lm-hash-storage-enabled

info:
  name: LM Hash Storage Enabled
  author: princechaddha
  severity: high
  description: Checks if LM hashes are stored, which is an insecure practice.
  impact: |
    Storing LM hashes can lead to easier password cracking due to the weak nature of the LM hashing algorithm.
  remediation: |
    Disable LM hash storage by setting the NoLMHash registry key to prevent storing weak LM hashes.
  tags: windows,hashing,security,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'NoLMHash'

    matchers:
      - type: word
        words:
          - "NoLmHash     : 0"
# digest: 4b0a00483046022100c1c6267c5c6ba4bdcd4a1ed653dac27a7e3003e25352290e55acbac75ca5c7790221009f572500b4ebd0199f9e38f655aac11ca239021f712198311bb2475c649b9dca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lm-hash-storage-enabled-lm-hash-storage-enabled.yaml`](../../pocs/2025/2025_lm-hash-storage-enabled-lm-hash-storage-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/lm-hash-storage-enabled.yaml
- 无
