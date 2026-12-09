---
title: 'rpc-enabled: Unnecessary RPC Service (rstatd) Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rpc enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/rpc-enabled.yaml
biupoc_url: https://poc.biu.life/ti/gyKiPvYtQaTrjajDcYSpOQlfLiiZ9ghuaCICdtzZrwfDAHkkAHLESKr-I6PMysPzV4z1l_kllMb6yIW9US06KzjD9ceYcVc2-Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/rpc-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
---

# rpc-enabled: Unnecessary RPC Service (rstatd) Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gyKiPvYtQaTrjajDcYSpOQlfLiiZ9ghuaCICdtzZrwfDAHkkAHLESKr-I6PMysPzV4z1l_kllMb6yIW9US06KzjD9ceYcVc2-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rpc enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unnecessary RPC services like rstatd were enabled, allowing attackers to exploit buffer overflow, DoS, or remote execution vulnerabilities to gain root privileges and compromise the system.These services were expected to be disabled unless explicitly required.

## PoC

```yaml
id: rpc-enabled

info:
  name: Unnecessary RPC Service (rstatd) Enabled
  author: songyaeji
  severity: high
  description: |
    Unnecessary RPC services like rstatd were enabled, allowing attackers to exploit buffer overflow, DoS, or remote execution vulnerabilities to gain root privileges and compromise the system.These services were expected to be disabled unless explicitly required.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,compliance,kisas

self-contained: true

code:
  - engine:
      - bash
    source: |
      if [ -f /etc/xinetd.d/rstatd ]; then
        if grep -qE 'disable\s*=\s*no' /etc/xinetd.d/rstatd; then
          echo "[VULNERABLE] rstatd RPC service is enabled in xinetd"
        else
          echo "[SAFE] rstatd RPC service is disabled in xinetd"
        fi
      elif systemctl is-active --quiet rstatd 2>/dev/null; then
        echo "[VULNERABLE] rstatd service is active under systemd"
      else
        echo "[SAFE] rstatd service not found"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4b0a00483046022100f6750e913cde576eb96f1c12fb0f90474840d40783c1e161429833ad56d220b4022100930976aea7d528355a4292f446f0d04e47a668ee56c75baaadea94fb96d2441d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rpc-enabled-unnecessary-rpc-service-rstatd-enabled.yaml`](../../pocs/2025/2025_rpc-enabled-unnecessary-rpc-service-rstatd-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/rpc-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
