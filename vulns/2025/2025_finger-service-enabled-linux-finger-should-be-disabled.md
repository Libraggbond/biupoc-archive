---
title: 'finger-service-enabled: Linux Finger Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: finger service enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/finger-service-enabled.yaml
biupoc_url: https://poc.biu.life/ti/QYnYe_pcQmE0uz-bNhkYftZozNKBK32NVBDpcihSPLoXZFAVmb6YSO7-M9OBiP07_iWyWVd1ioR2_QgxgLBeP6XDx5XpsDMCsQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/f8170670d3a0dc158b4fb472197e51e1703534d5
- https://community.cisco.com/t5/networking-knowledge-base/how-to-enable-and-disable-the-finger-service-or-protocol-in/ta-p/3113260
- https://www.tenable.com/audits/items/DISA_STIG_Cisco_L2_Switch_V8R26.audit:e41eabcc096f92c6697dfba2a7bbe059
- https://cqr.company/wiki/protocols/finger/
- https://www.slashroot.in/finger-server-configuration-linux
---

# finger-service-enabled: Linux Finger Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QYnYe_pcQmE0uz-bNhkYftZozNKBK32NVBDpcihSPLoXZFAVmb6YSO7-M9OBiP07_iWyWVd1ioR2_QgxgLBeP6XDx5XpsDMCsQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：finger service enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Finger service was enabled on the system and exposed user account details to unauthorized users, which could have been used in password-based attacks or user enumeration.It was checked in both xinetd and systemd environments.

## PoC

```yaml
id: finger-service-enabled

info:
  name: Linux Finger Should Be Disabled
  author: songyaeji
  severity: high
  description: |
    The Finger service was enabled on the system and exposed user account details to unauthorized users, which could have been used in password-based attacks or user enumeration.It was checked in both xinetd and systemd environments.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,code,audit,compliance,kisas

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if [ -f /etc/xinetd.d/finger ]; then
        disable_status=$(grep -i 'disable' /etc/xinetd.d/finger | grep -v '^#' | awk -F '=' '{print $2}' | xargs)
        if [ "$disable_status" = "no" ]; then
          echo "[VULNERABLE] Finger service is enabled via xinetd (disable = no)"
        elif [ -z "$disable_status" ]; then
          echo "[UNKNOWN] Finger service config found but no disable directive"
        else
          echo "[SAFE] Finger service is disabled in xinetd"
        fi
      elif systemctl is-active --quiet finger 2>/dev/null; then
        echo "[VULNERABLE] Finger service is active under systemd"
      else
        echo "[SAFE] Finger service not found"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4b0a00483046022100fd961710afcaa51c59ad26cd14dac20be07b92c68df9117ecfd3378b7a38a947022100824452bade1c3d45e18321b7ab0e61b3bd6cad55e57ae2180a8c5df4618d7ea5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_finger-service-enabled-linux-finger-should-be-disabled.yaml`](../../pocs/2025/2025_finger-service-enabled-linux-finger-should-be-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/finger-service-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/f8170670d3a0dc158b4fb472197e51e1703534d5
- https://community.cisco.com/t5/networking-knowledge-base/how-to-enable-and-disable-the-finger-service-or-protocol-in/ta-p/3113260
- https://www.tenable.com/audits/items/DISA_STIG_Cisco_L2_Switch_V8R26.audit:e41eabcc096f92c6697dfba2a7bbe059
- https://cqr.company/wiki/protocols/finger/
- https://www.slashroot.in/finger-server-configuration-linux
