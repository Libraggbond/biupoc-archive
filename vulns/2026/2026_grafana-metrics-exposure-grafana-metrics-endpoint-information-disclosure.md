---
title: 'grafana-metrics-exposure: Grafana Metrics Endpoint - Information Disclosure'
cve: ''
severity: 低危
type: ''
vendor: grafana
product: Grafana Metrics Exposure
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/grafana-metrics-exposure.yaml
biupoc_url: https://poc.biu.life/ti/A8SZw8_kB3m-P3XfztWxMUVymGCzImmYyA-F7wJwKDOkJOPaLVZ2OmEiFNc34KL4D32ic8kMi9_41imb20epy1e8aV-iv_TWYBLTRJ86Xp4U9vdTcDoV
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/grafana-metrics-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/grafana-metrics-endpoint-information-disclosure_28501
- https://s4e.io/tools/grafana-metrics-endpoint-information-disclosure-detection-scanner
- https://grafana.com/docs/grafana-cloud/monitor-infrastructure/integrations/integration-reference/integration-metrics-endpoint/
- https://github.com/grafana/grafana/issues/118173
- https://bugcrowd.com/disclosures/a2dbc42c-f4e5-4af4-97e0-0ce9c49f14be/unauthenticated-metrics-endpoint-exposes-sensitive-internal-grafana-nasa-infrastructure-data
- https://hackerone.com/reports/1448218
- https://grafana.com/docs/grafana/latest/setup-grafana/set-up-grafana-monitoring/
- https://gitlab.com/gitlab-org/gitlab/-/issues/31098
---

# grafana-metrics-exposure: Grafana Metrics Endpoint - Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A8SZw8_kB3m-P3XfztWxMUVymGCzImmYyA-F7wJwKDOkJOPaLVZ2OmEiFNc34KL4D32ic8kMi9_41imb20epy1e8aV-iv_TWYBLTRJ86Xp4U9vdTcDoV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Grafana Metrics Exposure
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Grafana metrics endpoint exposed without authentication revealed sensitive infrastructure information, including version, edition, user counts, dashboard statistics, datasources, and database connection details.

## PoC

```yaml
id: grafana-metrics-exposure

info:
  name: Grafana Metrics Endpoint - Information Disclosure
  author: 0x_Akoko
  severity: low
  description: |
    Detected Grafana metrics endpoint exposed without authentication revealed sensitive infrastructure information, including version, edition, user counts, dashboard statistics, datasources, and database connection details.
  reference:
    - https://grafana.com/docs/grafana/latest/setup-grafana/set-up-grafana-monitoring/
    - https://hackerone.com/reports/1448218
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: grafana,exposure,metrics,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - "grafana_build_info"
          - "# TYPE grafana_"
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

    extractors:
      - type: regex
        name: version
        part: body
        group: 1
        regex:
          - 'grafana_build_info\{[^}]*version="([0-9.]+)"'
# digest: 490a0046304402204940f3d30cbf9b669e60ffdcf728cbff5bd484bb646d61d5d4ca1092ec09d7b0022051ba1edcd0cf28f70e319c1f0324917cc24e2d5f4a7d5ee687df1d7e6d2ce35b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_grafana-metrics-exposure-grafana-metrics-endpoint-information-disclosure.yaml`](../../pocs/2026/2026_grafana-metrics-exposure-grafana-metrics-endpoint-information-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/grafana-metrics-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/grafana-metrics-endpoint-information-disclosure_28501
- https://s4e.io/tools/grafana-metrics-endpoint-information-disclosure-detection-scanner
- https://grafana.com/docs/grafana-cloud/monitor-infrastructure/integrations/integration-reference/integration-metrics-endpoint/
- https://github.com/grafana/grafana/issues/118173
- https://bugcrowd.com/disclosures/a2dbc42c-f4e5-4af4-97e0-0ce9c49f14be/unauthenticated-metrics-endpoint-exposes-sensitive-internal-grafana-nasa-infrastructure-data
- https://hackerone.com/reports/1448218
- https://grafana.com/docs/grafana/latest/setup-grafana/set-up-grafana-monitoring/
- https://gitlab.com/gitlab-org/gitlab/-/issues/31098
