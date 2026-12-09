---
title: 'linux-rlogin-service: rlogin Service Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: linux rlogin service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rlogin-service.yaml
biupoc_url: https://poc.biu.life/ti/KLVGQtXWtug8VZjaqCUiGDh0O5i1NrMuAi6kQGtiE-91TXI48hEq9TMIkZCS1TGKdmzJeoyr7GQodtRt_dCWY22_pkjItA
references:
- https://www.ibm.com/support/pages/ibm-aix-how-disable-rsh-and-rlogin-services
- https://community.hpe.com/t5/operating-system-hp-ux/how-to-disable-rlogin-and-rsh-function/td-p/4405311
- https://stackoverflow.com/questions/47627581/how-to-disable-rsh-and-rlogin-service-on-debian-7-8
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-insecure-services/how-to-disable-remote-shell-in-linux.html
- https://www.infosecinstitute.com/resources/operating-system-security/linux-hardening/
- https://www.tenable.com/plugins/nessus/10205
- https://www.ssh.com/academy/ssh/rlogin
- https://www.virtuesecurity.com/kb/rlogin-service-enabled/
- https://learn.microsoft.com/en-us/azure/governance/policy/samples/guest-configuration-baseline-linux
- https://itsupport.umd.edu/itsupport/?id=kb_article_view&sysparm_article=KB0010053
---

# linux-rlogin-service: rlogin Service Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KLVGQtXWtug8VZjaqCUiGDh0O5i1NrMuAi6kQGtiE-91TXI48hEq9TMIkZCS1TGKdmzJeoyr7GQodtRt_dCWY22_pkjItA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：linux rlogin service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Assessed the operational status of the rlogin service on the system.Running rlogin could have allowed unauthorized users to gain access or extract sensitive information, representing a significant security risk.

## PoC

```yaml
id: linux-rlogin-service

info:
  name: rlogin Service Should Be Disabled
  author: songyaeji
  severity: high
  description: |
    Assessed the operational status of the rlogin service on the system.Running rlogin could have allowed unauthorized users to gain access or extract sensitive information, representing a significant security risk.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if grep -i 'disable[[:space:]]*=[[:space:]]*no' /etc/xinetd.d/rlogin 2>/dev/null; then
          echo "[VULNERABLE] rlogin service is enabled"
      else
          echo "[SAFE] rlogin service is disabled"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4b0a00483046022100c6f1c8b6c83616490a00bc065ea6a8c8894a3a5c6163a952ac9f582026bfc9a5022100a9495cbde17bb7a534ecad34c9b2dc13f2adac753067701c127423b9a5c55451:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-rlogin-service-rlogin-service-should-be-disabled.yaml`](../../pocs/2025/2025_linux-rlogin-service-rlogin-service-should-be-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rlogin-service.yaml
- https://www.ibm.com/support/pages/ibm-aix-how-disable-rsh-and-rlogin-services
- https://community.hpe.com/t5/operating-system-hp-ux/how-to-disable-rlogin-and-rsh-function/td-p/4405311
- https://stackoverflow.com/questions/47627581/how-to-disable-rsh-and-rlogin-service-on-debian-7-8
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-insecure-services/how-to-disable-remote-shell-in-linux.html
- https://www.infosecinstitute.com/resources/operating-system-security/linux-hardening/
- https://www.tenable.com/plugins/nessus/10205
- https://www.ssh.com/academy/ssh/rlogin
- https://www.virtuesecurity.com/kb/rlogin-service-enabled/
- https://learn.microsoft.com/en-us/azure/governance/policy/samples/guest-configuration-baseline-linux
- https://itsupport.umd.edu/itsupport/?id=kb_article_view&sysparm_article=KB0010053
