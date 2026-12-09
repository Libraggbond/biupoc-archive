---
title: 'audit-logs-not-archived: Audit Logs Not Archived When Full'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Audit Logs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/audit-logs-not-archived.yaml
biupoc_url: https://poc.biu.life/ti/aeW31cwcoXkJhDjL3taxw-t_G3rwuAe01FffVPaT95_TH9r0Wq2IlDC6TzxQV-TDeaM7b7Ob2QJojOSFuMh86Zhb_RacwT19vQ
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://discuss.hashicorp.com/t/vault-audit-logs-stopping-daily-not-logging/18516
- https://github.com/hashicorp/vault/issues/18943
- https://my.f5.com/manage/s/article/K01180401
- https://community.spiceworks.com/t/event-log-archiving-server-core-2019/769646
- https://www.juniper.net/documentation/us/en/software/cso6.2.0/cso-ap-user-guide/topics/task/ap-audit-logs-purging.html
- https://community.progress.com/s/article/Event-Archiver-Fails-to-Archive-a-Full-Log-File-1307717761273
- https://www.manageengine.com/microsoft-365-management-reporting/microsoft-365-audit-logs-archiving.html
- https://learn.microsoft.com/en-us/answers/questions/2078717/configuring-event-log-archiving-and-auto-deletion
- https://userapps.support.sap.com/sap/support/knowledge/en/3137004
---

# audit-logs-not-archived: Audit Logs Not Archived When Full

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aeW31cwcoXkJhDjL3taxw-t_G3rwuAe01FffVPaT95_TH9r0Wq2IlDC6TzxQV-TDeaM7b7Ob2QJojOSFuMh86Zhb_RacwT19vQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Audit Logs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if audit logs are not archived when full, leading to potential data loss.

## PoC

```yaml
id: audit-logs-not-archived

info:
  name: Audit Logs Not Archived When Full
  author: princechaddha
  severity: high
  description: Checks if audit logs are not archived when full, leading to potential data loss.
  impact: |
    Failure to archive full logs could result in the loss of crucial audit data, hindering forensic analysis and incident response.
  remediation: |
    Enable log archiving to preserve important security event data.
  tags: windows,audit,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    pattern: "*.ps1"
    source: |
      wevtutil get-log security

    matchers:
      - type: word
        words:
          - "retention: false"
# digest: 4a0a00473045022031a2f69be664ee91ab5f1221d2e6cb923a5ebaf2ff7a1c027b42e4bdfa8e4b80022100d96550326b8dc4b1b8c29b91e49d3b0193d9e38243aa3aa477fa16ab31f5bd85:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_audit-logs-not-archived-audit-logs-not-archived-when-full.yaml`](../../pocs/2025/2025_audit-logs-not-archived-audit-logs-not-archived-when-full.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/audit-logs-not-archived.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://discuss.hashicorp.com/t/vault-audit-logs-stopping-daily-not-logging/18516
- https://github.com/hashicorp/vault/issues/18943
- https://my.f5.com/manage/s/article/K01180401
- https://community.spiceworks.com/t/event-log-archiving-server-core-2019/769646
- https://www.juniper.net/documentation/us/en/software/cso6.2.0/cso-ap-user-guide/topics/task/ap-audit-logs-purging.html
- https://community.progress.com/s/article/Event-Archiver-Fails-to-Archive-a-Full-Log-File-1307717761273
- https://www.manageengine.com/microsoft-365-management-reporting/microsoft-365-audit-logs-archiving.html
- https://learn.microsoft.com/en-us/answers/questions/2078717/configuring-event-log-archiving-and-auto-deletion
- https://userapps.support.sap.com/sap/support/knowledge/en/3137004
