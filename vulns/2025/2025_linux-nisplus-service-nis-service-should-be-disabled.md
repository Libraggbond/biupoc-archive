---
title: 'linux-nisplus-service: NIS+ Service Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: linux nis plus service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-nisplus-service.yaml
biupoc_url: https://poc.biu.life/ti/6m0dgc7W96_tjUf_1p9nlzivBBPGPvTSavfN8Lh_OQcjUzxi4VOx91LeRMbpR4R1NS9xKWr6IBIq9Qu7MZACop1D_BndTYT7cw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/CIS_Oracle_Solaris_11.4_L1_v1.0.0.audit:eb4aca7779ac63112f5ee577df945d85
- https://support.icompaas.com/support/solutions/articles/62000235169-ensure-nis-server-services-are-disabled-and-not-running
- https://en.wikipedia.org/wiki/NIS%2B
- https://secscan.acron.pl/centos7/2/2/16
- https://www.tldp.org/HOWTO/NIS-HOWTO.html
- https://www.tldp.org/HOWTO/NIS-HOWTO/nisplus.html
---

# linux-nisplus-service: NIS+ Service Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6m0dgc7W96_tjUf_1p9nlzivBBPGPvTSavfN8Lh_OQcjUzxi4VOx91LeRMbpR4R1NS9xKWr6IBIq9Qu7MZACop1D_BndTYT7cw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：linux nis plus service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Evaluated the status of NIS+ service daemons on the system.Active NIS+ services could have permitted unauthorized users to escalate privileges or access sensitive account information, representing a significant security risk.

## PoC

```yaml
id: linux-nisplus-service

info:
  name: NIS+ Service Should Be Disabled
  author: songyaeji
  severity: high
  description: |
    Evaluated the status of NIS+ service daemons on the system.Active NIS+ services could have permitted unauthorized users to escalate privileges or access sensitive account information, representing a significant security risk.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if command -v systemctl >/dev/null 2>&1; then
          if systemctl is-active --quiet rpc.yppasswdd rpc.yppupdated ypxfrd; then
              echo "[VULNERABLE] NIS+ service is running"
              systemctl status rpc.yppasswdd rpc.yppupdated ypxfrd
          else
              echo "[SAFE] NIS+ service is not running"
          fi
      else
          running=$(ps -ef | egrep "rpc.yppasswdd|rpc.yppupdated|ypxfrd" | grep -v grep)
          if [ -n "$running" ]; then
              echo "[VULNERABLE] NIS+ service is running"
              echo "$running"
          else
              echo "[SAFE] NIS+ service is not running"
          fi
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4b0a00483046022100ec34476a472e1a3b3be1d9a49138bc89f071403a821f0a1faef12d98134ca6fa022100ca746f642a4eb1564535e3ceafdde417713b4d795f53ecd7c874cae12a7587f8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-nisplus-service-nis-service-should-be-disabled.yaml`](../../pocs/2025/2025_linux-nisplus-service-nis-service-should-be-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-nisplus-service.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/CIS_Oracle_Solaris_11.4_L1_v1.0.0.audit:eb4aca7779ac63112f5ee577df945d85
- https://support.icompaas.com/support/solutions/articles/62000235169-ensure-nis-server-services-are-disabled-and-not-running
- https://en.wikipedia.org/wiki/NIS%2B
- https://secscan.acron.pl/centos7/2/2/16
- https://www.tldp.org/HOWTO/NIS-HOWTO.html
- https://www.tldp.org/HOWTO/NIS-HOWTO/nisplus.html
