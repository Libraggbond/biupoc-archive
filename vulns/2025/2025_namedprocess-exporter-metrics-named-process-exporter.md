---
title: 'namedprocess-exporter-metrics: Named Process Exporter'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Named Process Exporter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/namedprocess-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/Mo2Wv0J0UIogzVyNAkqYa-G90nwA80lMsR18-nDlZjGi9pUEzG2dg3G3hg88Qes15roUlfhu3-UcmzSUMv0B5Bo
references:
- https://github.com/ncabatoff/process-exporter
- https://github.com/ncabatoff/process-exporter/blob/master/README.md
- https://developer.couchbase.com/tutorial-process-exporter-setup/
- https://dev.to/email2vimalraj/capturing-username-in-process-exporter-with-prometheus-je2
- https://grafana.com/docs/agent/latest/static/configuration/integrations/process-exporter-config/
- https://github.com/ncabatoff/process-exporter/issues
- https://prometheus.io/docs/guides/process-exporter/
- https://grafana.com/docs/agent/latest/flow/reference/components/prometheus.exporter.process/
---

# namedprocess-exporter-metrics: Named Process Exporter

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mo2Wv0J0UIogzVyNAkqYa-G90nwA80lMsR18-nDlZjGi9pUEzG2dg3G3hg88Qes15roUlfhu3-UcmzSUMv0B5Bo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Named Process Exporter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Named process exporter is exposed.

## PoC

```yaml
id: namedprocess-exporter-metrics

info:
  name: Named Process Exporter
  author: DhiyaneshDk
  severity: low
  description: Named process exporter is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Named Process Exporter"
  tags: namedprocess,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "namedprocess"
          - "# HELP"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022031f927ee0f9ebe65a696dc4d6f69ae3531fc311a49a979376a5896d31a537dc3022100ed6f609d7fbe64f160bb62676356edf3a4ac2b09c49b31730fc6a1004392ecd5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_namedprocess-exporter-metrics-named-process-exporter.yaml`](../../pocs/2025/2025_namedprocess-exporter-metrics-named-process-exporter.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/namedprocess-exporter-metrics.yaml
- https://github.com/ncabatoff/process-exporter
- https://github.com/ncabatoff/process-exporter/blob/master/README.md
- https://developer.couchbase.com/tutorial-process-exporter-setup/
- https://dev.to/email2vimalraj/capturing-username-in-process-exporter-with-prometheus-je2
- https://grafana.com/docs/agent/latest/static/configuration/integrations/process-exporter-config/
- https://github.com/ncabatoff/process-exporter/issues
- https://prometheus.io/docs/guides/process-exporter/
- https://grafana.com/docs/agent/latest/flow/reference/components/prometheus.exporter.process/
