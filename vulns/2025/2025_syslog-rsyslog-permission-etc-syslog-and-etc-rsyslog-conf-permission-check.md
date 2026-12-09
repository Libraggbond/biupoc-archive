---
title: 'syslog-rsyslog-permission: /etc/syslog and /etc/rsyslog.conf Permission Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: syslogrsyslog
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/syslog-rsyslog-permission.yaml
biupoc_url: https://poc.biu.life/ti/iUI7Ad1IhZzF9i4P9jhcXdfdnwSbGeO_XcchVgso2wo6j5Docis-oo1NdwAmnpgnCjDCa42wV_Np6qug3GL5qntoizv1nwugNsv-pQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://access.redhat.com/solutions/39827
- https://stackoverflow.com/questions/71409268/try-to-specify-file-permissions-using-output-channels-in-syslog
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL5_v2.2.1_L1.audit:bb3057f9b212e1f290578ded4080f933
- https://superuser.com/questions/1713222/rsyslog-logs-readable-by-all-users
- https://www.claudiokuenzler.com/blog/657/rsyslog-ubuntu-xenial-no-logging-var-log-mail.log-permissions
- https://docs.datadoghq.com/security/default_rules/def-000-h0j/
- https://github.com/rsyslog/rsyslog/issues/5487
- https://man7.org/linux/man-pages/man5/rsyslog.conf.5.html
- https://www.ucartz.com/clients/knowledgebase/1207/How-to-change-the-default-permissions-of-log-files-created-by-rsyslog.html
---

# syslog-rsyslog-permission: /etc/syslog and /etc/rsyslog.conf Permission Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iUI7Ad1IhZzF9i4P9jhcXdfdnwSbGeO_XcchVgso2wo6j5Docis-oo1NdwAmnpgnCjDCa42wV_Np6qug3GL5qntoizv1nwugNsv-pQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：syslogrsyslog
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The /etc/syslog.conf or /etc/rsyslog.conf file was not owned by root or had insecure permissions,allowing attackers to manipulate logging settings to evade detection.

## PoC

```yaml
id: syslog-rsyslog-permission

info:
  name: /etc/syslog and /etc/rsyslog.conf Permission Check
  author: songyaeji
  severity: high
  description: |
    The /etc/syslog.conf or /etc/rsyslog.conf file was not owned by root or had insecure permissions,allowing attackers to manipulate logging settings to evade detection.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,kisa,audit,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      stat -c "%U %G %a" /etc/rsyslog.conf 2>/dev/null || echo "not-found"

  - engine:
      - sh
      - bash
    source: |
      stat -c "%U %G %a" /etc/syslog.conf 2>/dev/null || echo "not-found"

    matchers:
      - type: regex
        name: rsyslog
        part: code_1_response
        regex:
          - '^root\s+root\s+(600|644)$'

      - type: regex
        name: syslog
        part: code_2_response
        regex:
          - '^root\s+root\s+(600|644)$'
# digest: 4a0a00473045022057e616f66cdbb8c514a74c8b3d63748e4a400838e6e53d26b9dc1ff5f86796b2022100a6f9ca4535510294af9c6aef347cb8376c4ab27653abe22dae3bb0ad93d89d9a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_syslog-rsyslog-permission-etc-syslog-and-etc-rsyslog-conf-permission-check.yaml`](../../pocs/2025/2025_syslog-rsyslog-permission-etc-syslog-and-etc-rsyslog-conf-permission-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/syslog-rsyslog-permission.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://access.redhat.com/solutions/39827
- https://stackoverflow.com/questions/71409268/try-to-specify-file-permissions-using-output-channels-in-syslog
- https://www.tenable.com/audits/items/CIS_Red_Hat_EL5_v2.2.1_L1.audit:bb3057f9b212e1f290578ded4080f933
- https://superuser.com/questions/1713222/rsyslog-logs-readable-by-all-users
- https://www.claudiokuenzler.com/blog/657/rsyslog-ubuntu-xenial-no-logging-var-log-mail.log-permissions
- https://docs.datadoghq.com/security/default_rules/def-000-h0j/
- https://github.com/rsyslog/rsyslog/issues/5487
- https://man7.org/linux/man-pages/man5/rsyslog.conf.5.html
- https://www.ucartz.com/clients/knowledgebase/1207/How-to-change-the-default-permissions-of-log-files-created-by-rsyslog.html
