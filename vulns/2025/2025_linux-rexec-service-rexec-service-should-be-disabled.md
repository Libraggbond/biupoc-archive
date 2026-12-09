---
title: 'linux-rexec-service: rexec Service Should Be Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: linux-rexec-service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rexec-service.yaml
biupoc_url: https://poc.biu.life/ti/eGCbpK7idwlvJ9qFOFwZIUsrXssPR53C3LEYFWfp5giW-_f3uz6cYdpyI79WkcvoO47ZAYy4Hnmjyk0-MkSYeiKMo7Oe
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rexec-service.yaml
- https://www.linuxquestions.org/questions/linux-security-4/how-to-disable-rexec-4175745057-new/
- https://www.tenable.com/audits/items/DISA_STIG_Oracle_Linux_6_v1r17.audit:9b6dddff3bf608d45a1c891ded3fb35d
- https://ato-pathways.com/catalogs/xccdf/benchmarks/ssg-sle15-ds.xml:latest/items/xccdf_org.ssgproject.content_rule_service_rexec_disabled
- https://pentest-tools.com/vulnerabilities-exploits/the-rexec-service-is-running_10703
- https://www.tenable.com/plugins/nessus/10203
- https://www.linuxquestions.org/questions/linux-server-73/disabling-rexec-rsh-rlogin-and-rcp-on-debian-4175425605/
- https://cve.imfht.com/poc_detail/1186d1fb7d5b6cf864460045bc7daedf849fdd7c
---

# linux-rexec-service: rexec Service Should Be Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eGCbpK7idwlvJ9qFOFwZIUsrXssPR53C3LEYFWfp5giW-_f3uz6cYdpyI79WkcvoO47ZAYy4Hnmjyk0-MkSYeiKMo7Oe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：linux-rexec-service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Assessed the operational status of the rexec service on the system.Running rexec could have allowed unauthorized users to gain access or extract sensitive information, representing a significant security risk.

## PoC

```yaml
id: linux-rexec-service

info:
  name: rexec Service Should Be Disabled
  author: songyaeji
  severity: high
  description: |
    Assessed the operational status of the rexec service on the system.Running rexec could have allowed unauthorized users to gain access or extract sensitive information, representing a significant security risk.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if grep -i 'disable[[:space:]]*=[[:space:]]*no' /etc/xinetd.d/rexec 2>/dev/null; then
          echo "[VULNERABLE] rexec service is enabled"
      else
          echo "[SAFE] rexec service is disabled"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 490a00463044022003bbbed1e0bd7a6f80f662b6ecc935324f16f9097cf8c7fddaebca4e567fc26f02204a000af2bb0c14fb63940f14fd5e04647a2e49f2d56fecb1555ec9573f42c439:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-rexec-service-rexec-service-should-be-disabled.yaml`](../../pocs/2025/2025_linux-rexec-service-rexec-service-should-be-disabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-rexec-service.yaml
- https://www.linuxquestions.org/questions/linux-security-4/how-to-disable-rexec-4175745057-new/
- https://www.tenable.com/audits/items/DISA_STIG_Oracle_Linux_6_v1r17.audit:9b6dddff3bf608d45a1c891ded3fb35d
- https://ato-pathways.com/catalogs/xccdf/benchmarks/ssg-sle15-ds.xml:latest/items/xccdf_org.ssgproject.content_rule_service_rexec_disabled
- https://pentest-tools.com/vulnerabilities-exploits/the-rexec-service-is-running_10703
- https://www.tenable.com/plugins/nessus/10203
- https://www.linuxquestions.org/questions/linux-server-73/disabling-rexec-rsh-rlogin-and-rcp-on-debian-4175425605/
- https://cve.imfht.com/poc_detail/1186d1fb7d5b6cf864460045bc7daedf849fdd7c
