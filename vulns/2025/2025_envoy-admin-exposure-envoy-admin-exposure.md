---
title: 'envoy-admin-exposure: Envoy Admin Exposure'
cve: ''
severity: 中危
type: ''
vendor: envoyproxy
product: envoy admin exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/envoy-admin-exposure.yaml
biupoc_url: https://poc.biu.life/ti/sx_-YQNbpfhgCMqCFJ2nodFeb5JMdTWL80f0YIcgEUIrsPbmnqhxUytaCSW84UuAR8aPIsqJc0U
references:
- https://github.com/envoyproxy/gateway/security/advisories/GHSA-j777-63hf-hx76
- https://www.tenable.com/plugins/was/114570
- https://www.envoyproxy.io/docs/envoy/latest/start/quick-start/admin
- https://nvd.nist.gov/vuln/detail/CVE-2025-24030
- https://advisories.gitlab.com/pkg/golang/github.com/envoyproxy/gateway/CVE-2025-24030/
- https://www.envoyproxy.io/docs/envoy/latest/operations/admin.html
- https://gateway.envoyproxy.io/docs/tasks/security/threat-model/
- https://medium.com/@rettori/envoy-proxy-high-severity-vulnerabilities-that-can-lead-to-exposure-of-unauthorized-services-e5af25b022de
- https://github.com/envoyproxy/envoy/issues/2763
- https://projectcontour.io/docs/1.24/troubleshooting/envoy-admin-interface/
---

# envoy-admin-exposure: Envoy Admin Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sx_-YQNbpfhgCMqCFJ2nodFeb5JMdTWL80f0YIcgEUIrsPbmnqhxUytaCSW84UuAR8aPIsqJc0U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：envoy admin exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Envoy Admin page exposed.

## PoC

```yaml
id: envoy-admin-exposure

info:
  name: Envoy Admin Exposure
  author: DhiyaneshDk
  severity: medium
  description: Envoy Admin page exposed.
  reference:
    - https://www.envoyproxy.io/docs/envoy/latest/
  classification:
    cpe: cpe:2.3:a:envoyproxy:envoy:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: envoyproxy
    product: envoy
    shodan-query: title:"Envoy Admin"
  tags: misconfig,envoy,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Envoy Admin</title>"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e9b5d16ecc98eda98978ce2e91d0ac8d8a9cd375680383bbfbbb1749b737cf8b02201c9a5b767f2ad96ad366179d45afb040499478f6c859e712c01b0ff9c98b7669:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_envoy-admin-exposure-envoy-admin-exposure.yaml`](../../pocs/2025/2025_envoy-admin-exposure-envoy-admin-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/envoy-admin-exposure.yaml
- https://github.com/envoyproxy/gateway/security/advisories/GHSA-j777-63hf-hx76
- https://www.tenable.com/plugins/was/114570
- https://www.envoyproxy.io/docs/envoy/latest/start/quick-start/admin
- https://nvd.nist.gov/vuln/detail/CVE-2025-24030
- https://advisories.gitlab.com/pkg/golang/github.com/envoyproxy/gateway/CVE-2025-24030/
- https://www.envoyproxy.io/docs/envoy/latest/operations/admin.html
- https://gateway.envoyproxy.io/docs/tasks/security/threat-model/
- https://medium.com/@rettori/envoy-proxy-high-severity-vulnerabilities-that-can-lead-to-exposure-of-unauthorized-services-e5af25b022de
- https://github.com/envoyproxy/envoy/issues/2763
- https://projectcontour.io/docs/1.24/troubleshooting/envoy-admin-interface/
