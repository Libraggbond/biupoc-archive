---
title: 'linux-nis-service: NIS Service Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: linux nis service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-nis-service.yaml
biupoc_url: https://poc.biu.life/ti/n527XEcbpItBXa0WrYiCr-TLkh4ABrO5Ocuuz6W_yeI5x-tvt7MkkXoZa-d5S_PPdQqCY4NyJ-eZtN2rAsExiHZyFUE
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/CIS_Oracle_Solaris_11.4_L1_v1.0.0.audit:eb4aca7779ac63112f5ee577df945d85
- https://support.icompaas.com/support/solutions/articles/62000235169-ensure-nis-server-services-are-disabled-and-not-running
- https://secscan.acron.pl/centos7/2/2/16
- https://docs.oracle.com/cd/E37838_01/html/E61011/nissetup-11.html
- https://docs.redhat.com/ko/documentation/red_hat_enterprise_linux/10/html/using_systemd_unit_files_to_customize_and_optimize_your_system/a-guide-to-selecting-services-that-can-be-safely-disabled
---

# linux-nis-service: NIS Service Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n527XEcbpItBXa0WrYiCr-TLkh4ABrO5Ocuuz6W_yeI5x-tvt7MkkXoZa-d5S_PPdQqCY4NyJ-eZtN2rAsExiHZyFUE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：linux nis service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Evaluated the status of NIS service daemons on the system. Active NIS services could have permitted unauthorized users to escalate privileges or access sensitive account information, posing a significant security risk.

## PoC

```yaml
id: linux-nis-service

info:
  name: NIS Service Should Be Disabled
  author: songyaeji
  severity: high
  description: |
    Evaluated the status of NIS service daemons on the system. Active NIS services could have permitted unauthorized users to escalate privileges or access sensitive account information, posing a significant security risk.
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
          if systemctl is-active --quiet ypserv ypbind; then
              echo "[VULNERABLE] NIS service is running"
              systemctl status ypserv ypbind
          else
              echo "[SAFE] NIS service is not running"
          fi
      else
          running=$(ps -ef | egrep "ypserv|ypbind" | grep -v grep)
          if [ -n "$running" ]; then
              echo "[VULNERABLE] NIS service is running"
              echo "$running"
          else
              echo "[SAFE] NIS service is not running"
          fi
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4a0a00473045022100b5b0f42b84f5cd2ca06b1a201d906667dc91a01dfd53273bdc01b3a65cc4595d0220603376d78e13e2573dd6af85849d0e5c9d897410e6be681645167165bc5d2a62:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-nis-service-nis-service-should-be-disabled.yaml`](../../pocs/2025/2025_linux-nis-service-nis-service-should-be-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-nis-service.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://www.tenable.com/audits/items/CIS_Oracle_Solaris_11.4_L1_v1.0.0.audit:eb4aca7779ac63112f5ee577df945d85
- https://support.icompaas.com/support/solutions/articles/62000235169-ensure-nis-server-services-are-disabled-and-not-running
- https://secscan.acron.pl/centos7/2/2/16
- https://docs.oracle.com/cd/E37838_01/html/E61011/nissetup-11.html
- https://docs.redhat.com/ko/documentation/red_hat_enterprise_linux/10/html/using_systemd_unit_files_to_customize_and_optimize_your_system/a-guide-to-selecting-services-that-can-be-safely-disabled
