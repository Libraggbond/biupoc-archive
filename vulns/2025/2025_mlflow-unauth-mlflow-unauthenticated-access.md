---
title: 'mlflow-unauth: Mlflow - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: lfprojects
product: Mlflow
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mlflow-unauth.yaml
biupoc_url: https://poc.biu.life/ti/cIyDQsQFaW__ZxKC2KMaX_5Hc6g9SseVbn7uVf8GT17asKl-wl_cqyeRJviM7nRfoYMYfcq-KyFjfE_K4j6j
references:
- https://www.tenable.com/plugins/was/114324
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-mlflow/
- https://s4e.io/tools/mlflow-unauthenticated-access-scanner
- https://www.offsec.com/blog/cve-2024-2928/
- https://www.sentinelone.com/vulnerability-database/cve-2026-0545/
- https://www.thehackerwire.com/mlflow-unauthenticated-job-access-leading-to-rce-cve-2026-0545/
- https://nvd.nist.gov/vuln/detail/CVE-2026-2635
- https://github.com/advisories/GHSA-gq3w-7jj3-x7gr
- https://www.sentinelone.com/vulnerability-database/cve-2026-2635/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/mlflow-unauth.yaml
---

# mlflow-unauth: Mlflow - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cIyDQsQFaW__ZxKC2KMaX_5Hc6g9SseVbn7uVf8GT17asKl-wl_cqyeRJviM7nRfoYMYfcq-KyFjfE_K4j6j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Mlflow
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthenticated Access to MLflow dashboard.

## PoC

```yaml
id: mlflow-unauth

info:
  name: Mlflow - Unauthenticated Access
  author: pussycat0x
  severity: high
  description: |
    Unauthenticated Access to MLflow dashboard.
  remediation: Add User Authentication
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"mlflow"
    product: mlflow
    vendor: lfprojects
    fofa-query:
      - app="mlflow"
      - title="mlflow"
    google-query: intitle:"mlflow"
  tags: unauth,mlflow,oss,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ajax-api/2.0/preview/mlflow/experiments/get?experiment_id=0"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "experiment_id"
          - "name"
          - "artifact_location"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f9cbd8148ac5c30731b4f218ce58121671e59b60c954cff5b94b8af80949175e022100a257a13519d7fe862c3c8c0e710faefa6c76d41b938cdf8ae2b63b0f219c1cdb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mlflow-unauth-mlflow-unauthenticated-access.yaml`](../../pocs/2025/2025_mlflow-unauth-mlflow-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mlflow-unauth.yaml
- https://www.tenable.com/plugins/was/114324
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-mlflow/
- https://s4e.io/tools/mlflow-unauthenticated-access-scanner
- https://www.offsec.com/blog/cve-2024-2928/
- https://www.sentinelone.com/vulnerability-database/cve-2026-0545/
- https://www.thehackerwire.com/mlflow-unauthenticated-job-access-leading-to-rce-cve-2026-0545/
- https://nvd.nist.gov/vuln/detail/CVE-2026-2635
- https://github.com/advisories/GHSA-gq3w-7jj3-x7gr
- https://www.sentinelone.com/vulnerability-database/cve-2026-2635/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/mlflow-unauth.yaml
