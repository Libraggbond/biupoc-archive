---
title: 'audit-log-path-set: Ensure audit-log-path set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: audit log path set
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-audit-log-path-set.yaml
biupoc_url: https://poc.biu.life/ti/1VepMXSVQhAHG9AbzhFZv-aVGeOHYMnAaJOdhT2ZmVzEJAFQYuZfpOTzKUZ7CjsHUNHJ9PTItoYc
references:
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.5.1_Level_1.audit:420cb52f9fbc39a88cd5e74ba5be38ef
- https://www.tenable.com/audits/items/CIS_Red_Hat_OpenShift_Container_Platform_v1.8.0_L1.audit:0e7b56be8d38097f4a5a0ed8a314d921
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-audit-log-path-argument-is-set
- https://guides.spectralops.io/docs/d9_k8s_log_01
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
---

# audit-log-path-set: Ensure audit-log-path set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1VepMXSVQhAHG9AbzhFZv-aVGeOHYMnAaJOdhT2ZmVzEJAFQYuZfpOTzKUZ7CjsHUNHJ9PTItoYc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：audit log path set
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the audit-log-path argument is properly set in the Kubernetes API server configuration, which is essential for maintaining a reliable audit trail.

## PoC

```yaml
id: audit-log-path-set

info:
  name: Ensure audit-log-path set
  author: princechaddha
  severity: medium
  description: Checks if the audit-log-path argument is properly set in the Kubernetes API server configuration, which is essential for maintaining a reliable audit trail.
  impact: |
    Without the audit-log-path argument, Kubernetes does not record API server audit logs, reducing the visibility into operations and making it harder to detect and respond to malicious activities.
  remediation: |
    Configure the Kubernetes API server to include the audit-log-path argument pointing to a secure, writeable directory where audit logs will be stored. Ensure that this directory is properly secured and regularly monitored.
  reference:
    - https://kubernetes.io/docs/tasks/debug-application-cluster/audit/
  tags: cloud,devops,kubernetes,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "audit-log-path"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      kubectl get pods -n kube-system -l component=kube-apiserver -o jsonpath="{.items[*].spec.containers[*].command}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'kube-apiserver'

      - type: word
        words:
          - "audit-log-path"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"API server configuration is missing the " + argument + " argument."'
# digest: 4a0a00473045022100e1b50502c2e2de455c7c71383104eba2e2a2a1f4ceeb94e47ac0de8c9c2e5706022062b56c1260112007885e0db54e7fe0fa25f490378366d214b425f7afff07df2b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_audit-log-path-set-ensure-audit-log-path-set.yaml`](../../pocs/2025/2025_audit-log-path-set-ensure-audit-log-path-set.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-audit-log-path-set.yaml
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.5.1_Level_1.audit:420cb52f9fbc39a88cd5e74ba5be38ef
- https://www.tenable.com/audits/items/CIS_Red_Hat_OpenShift_Container_Platform_v1.8.0_L1.audit:0e7b56be8d38097f4a5a0ed8a314d921
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-audit-log-path-argument-is-set
- https://guides.spectralops.io/docs/d9_k8s_log_01
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
