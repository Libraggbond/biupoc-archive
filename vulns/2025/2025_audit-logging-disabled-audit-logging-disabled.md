---
title: 'audit-logging-disabled: Audit Logging Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: 审计日志未启用
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/audit-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/a7gZeU7RLY-XQfWFZNPdb_ApnZAY1rI-Bo2U6RDAPQfj5qxOAeXhE2anmVdCOp5WHPkQLc5-BV3z3w
references:
- https://docs.datadoghq.com/security/default_rules/1bw-akj-fk6/
- https://learn.microsoft.com/en-us/purview/audit-log-enable-disable
- https://orca.security/resources/blog/elasticsearch-audit-logs-disabled/
- https://learn.microsoft.com/en-us/exchange/policy-and-compliance/mailbox-audit-logging/enable-or-disable
- https://cloud.google.com/logging/docs/audit
- https://orca.security/resources/blog/redshift-audit-logging-is-disabled/
- https://developer.hashicorp.com/vault/docs/commands/audit/disable
- https://attack.mitre.org/techniques/T1562/012/
---

# audit-logging-disabled: Audit Logging Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a7gZeU7RLY-XQfWFZNPdb_ApnZAY1rI-Bo2U6RDAPQfj5qxOAeXhE2anmVdCOp5WHPkQLc5-BV3z3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：审计日志未启用
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Check if audit logging for critical events is disabled.

## PoC

```yaml
id: audit-logging-disabled

info:
  name: Audit Logging Disabled
  author: princechaddha
  severity: high
  description: Check if audit logging for critical events is disabled.
  impact: |
    Disabling audit logging can lead to a lack of traceability for security incidents and breaches.
  remediation: |
    Enable audit logging for all critical security events to maintain a proper audit trail.
  tags: windows,audit-logging,security,code,windows-audit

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
      AuditPol /get /category:"Account Logon"
      AuditPol /get /category:"Account Management"

    matchers:
      - type: word
        words:
          - "User Account Management                 No Auditing"
          - "Computer Account Management             No Auditing"
          - "Security Group Management               No Auditing"
          - "Credential Validation                   No Auditing"
          - "Kerberos Authentication Service         No Auditing"
# digest: 4b0a00483046022100fe71dabfda7137e13789668bc1e7d21da174b4afffc49f8f543d3935bf723ce40221008dfd322fd276de6bde6bf54d432b1932995c35715d0b50f6d3ebf27b9fb8ba5f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_audit-logging-disabled-audit-logging-disabled.yaml`](../../pocs/2025/2025_audit-logging-disabled-audit-logging-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/audit-logging-disabled.yaml
- https://docs.datadoghq.com/security/default_rules/1bw-akj-fk6/
- https://learn.microsoft.com/en-us/purview/audit-log-enable-disable
- https://orca.security/resources/blog/elasticsearch-audit-logs-disabled/
- https://learn.microsoft.com/en-us/exchange/policy-and-compliance/mailbox-audit-logging/enable-or-disable
- https://cloud.google.com/logging/docs/audit
- https://orca.security/resources/blog/redshift-audit-logging-is-disabled/
- https://developer.hashicorp.com/vault/docs/commands/audit/disable
- https://attack.mitre.org/techniques/T1562/012/
