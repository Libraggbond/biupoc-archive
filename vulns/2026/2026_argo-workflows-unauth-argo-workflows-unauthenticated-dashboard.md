---
title: 'argo-workflows-unauth: Argo Workflows - Unauthenticated Dashboard'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Argo Workflows
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/argo-workflows-unauth.yaml
biupoc_url: https://poc.biu.life/ti/GXdSYMLsfbjcYkatIN6A7bPZoS9N_nSFarykik0ybjUO2x5oA6kH4VfcK4DIQfxE48k-veyyGwRVRGLx8xTyvWUzrnXvCX3tqQH1S3Aq
references:
- https://pentest-tools.com/vulnerabilities-exploits/argo-workflows-unauthenticated-dashboard_29124
- https://s4e.io/tools/argo-workflows-unauthenticated-dashboard-detection-scanner
- https://cve.imfht.com/poc_detail/7e56609aeb025bb06d19515956b9c0fbe383739f
- https://intezer.com/blog/new-attacks-on-kubernetes-via-misconfigured-argo-workflows/
- https://securityaffairs.com/120544/malware/kubernetes-attacks-argo-workflows.html
- https://argo-workflows.readthedocs.io/en/latest/security/
- https://blog.argoproj.io/practical-argo-workflows-hardening-dd8429acc1ce
---

# argo-workflows-unauth: Argo Workflows - Unauthenticated Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GXdSYMLsfbjcYkatIN6A7bPZoS9N_nSFarykik0ybjUO2x5oA6kH4VfcK4DIQfxE48k-veyyGwRVRGLx8xTyvWUzrnXvCX3tqQH1S3Aq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Argo Workflows
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

Argo Workflows dashboard is accessible without authentication. Argo Workflows is a Kubernetes-native workflow engine that can execute arbitrary containers and commands. Unauthenticated access allows viewing, creating, and modifying workflows.

## PoC

```yaml
id: argo-workflows-unauth

info:
  name: Argo Workflows - Unauthenticated Dashboard
  author: 0xBassia
  severity: high
  description: |
    Argo Workflows dashboard is accessible without authentication. Argo Workflows is a Kubernetes-native workflow engine that can execute arbitrary containers and commands. Unauthenticated access allows viewing, creating, and modifying workflows.
  impact: |
    An attacker can view all workflow executions and their logs (potentially containing secrets), submit new workflows that execute arbitrary containers in the Kubernetes cluster, and access service account tokens for further cluster exploitation.
  remediation: |
    Configure Argo Workflows SSO authentication or set --auth-mode=server in the argo-server deployment. Apply Kubernetes RBAC policies to restrict workflow creation.
  reference:
    - https://argo-workflows.readthedocs.io/en/latest/argo-server-auth-mode/
    - https://argo-workflows.readthedocs.io/en/latest/argo-server-sso/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:L
    cvss-score: 9.4
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Argo Workflows"
  tags: misconfig,argo,kubernetes,unauth,workflow

http:
  - method: GET
    path:
      - '{{BaseURL}}/api/v1/workflows/argo'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"metadata"'
          - '"items"'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008eea12d714421f82dbea9ce90333d9f64875ca4f2dd43da0ced9e739fe85c3b9022100e212bf4c09eb4df846e6f32f1015922bb882e5e26935a4355cddf358712b4748:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_argo-workflows-unauth-argo-workflows-unauthenticated-dashboard.yaml`](../../pocs/2026/2026_argo-workflows-unauth-argo-workflows-unauthenticated-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/argo-workflows-unauth.yaml
- https://pentest-tools.com/vulnerabilities-exploits/argo-workflows-unauthenticated-dashboard_29124
- https://s4e.io/tools/argo-workflows-unauthenticated-dashboard-detection-scanner
- https://cve.imfht.com/poc_detail/7e56609aeb025bb06d19515956b9c0fbe383739f
- https://intezer.com/blog/new-attacks-on-kubernetes-via-misconfigured-argo-workflows/
- https://securityaffairs.com/120544/malware/kubernetes-attacks-argo-workflows.html
- https://argo-workflows.readthedocs.io/en/latest/security/
- https://blog.argoproj.io/practical-argo-workflows-hardening-dd8429acc1ce
