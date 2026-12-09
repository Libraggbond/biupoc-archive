---
title: 'blackbox-exporter-exposure: Blackbox Exporter - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: blackboxexporterexposure
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blackbox-exporter-exposure.yaml
biupoc_url: https://poc.biu.life/ti/jYfAOgbFSZl9_Ed-jOD72FrJ3ka9K6kr2i5CpiccCNjHOgF2lvi90h5FXqvsNmquP-M89mtj7GzKr2qTig
references:
- https://pentest-tools.com/vulnerabilities-exploits/blackbox-exporter-exposure_28213
- https://s4e.io/tools/blackbox-exporter-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/blackbox-exporter-exposure.yaml
- https://github.com/prometheus/blackbox_exporter
- https://cve.imfht.com/poc_detail/bdf8d67fc340e592675bbc38aef346ce6e06d464
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://prometheus.io/docs/guides/multi-target-exporter/
- https://www.opsramp.com/guides/prometheus-monitoring/prometheus-blackbox-exporter/
- https://github.com/prometheus/blackbox_exporter/blob/master/CONFIGURATION.md
---

# blackbox-exporter-exposure: Blackbox Exporter - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jYfAOgbFSZl9_Ed-jOD72FrJ3ka9K6kr2i5CpiccCNjHOgF2lvi90h5FXqvsNmquP-M89mtj7GzKr2qTig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：blackboxexporterexposure
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Blackbox Exporter was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: blackbox-exporter-exposure

info:
  name: Blackbox Exporter - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Blackbox Exporter was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Blackbox Exporter"
  tags: blackbox,misconfig,unauth,exporter,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "Blackbox Exporter","Recent Probes")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022025d08abcb786e21e84d8a1783e3ebe8d0ac63a1095df115e79fb1ab5572d79400221008ae0e2e18a0e150e31a72facbfa4ee1ce68883ddaa01d679d3c6021d70b18962:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_blackbox-exporter-exposure-blackbox-exporter-exposure.yaml`](../../pocs/2025/2025_blackbox-exporter-exposure-blackbox-exporter-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/blackbox-exporter-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/blackbox-exporter-exposure_28213
- https://s4e.io/tools/blackbox-exporter-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/blackbox-exporter-exposure.yaml
- https://github.com/prometheus/blackbox_exporter
- https://cve.imfht.com/poc_detail/bdf8d67fc340e592675bbc38aef346ce6e06d464
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-29
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
- https://prometheus.io/docs/guides/multi-target-exporter/
- https://www.opsramp.com/guides/prometheus-monitoring/prometheus-blackbox-exporter/
- https://github.com/prometheus/blackbox_exporter/blob/master/CONFIGURATION.md
