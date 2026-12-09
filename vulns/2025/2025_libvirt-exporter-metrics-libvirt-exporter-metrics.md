---
title: 'libvirt-exporter-metrics: Libvirt Exporter Metrics'
cve: ''
severity: 低危
type: ''
vendor: redhat
product: libvirt exporter metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/libvirt-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/Y6XzY-KCd7bBunRoTEF_y6jxPDtz5U4Aj_OIHrKd5aAD7cNfBvK1_Lyx-lx0foWlpBukgRn7-CmEpelw
references:
- https://github.com/Tinkoff/libvirt-exporter
- https://medium.com/btech-engineering/prometheus-libvirt-exporter-af02925ee6d6
- https://github.com/inovex/prometheus-libvirt-exporter
- https://discourse.charmhub.io/t/charmed-prometheus-libvirt-exporter-explanation-metrics/11370
- https://manpages.debian.org/unstable/prometheus-libvirt-exporter/prometheus-libvirt-exporter.1
- https://grafana.com/grafana/dashboards/13633-libvirt/
- https://hub.docker.com/r/bykva/libvirt-exporter
- https://github.com/kumina/libvirt_exporter
- https://snapcraft.io/prometheus-libvirt-exporter
- https://hub.docker.com/r/alekseizakharov/libvirt-exporter
---

# libvirt-exporter-metrics: Libvirt Exporter Metrics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y6XzY-KCd7bBunRoTEF_y6jxPDtz5U4Aj_OIHrKd5aAD7cNfBvK1_Lyx-lx0foWlpBukgRn7-CmEpelw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：libvirt exporter metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Libvirt Exporter is leaking metrics.

## PoC

```yaml
id: libvirt-exporter-metrics

info:
  name: Libvirt Exporter Metrics
  author: DhiyaneshDk
  severity: low
  description: Libvirt Exporter is leaking metrics.
  classification:
    cpe: cpe:2.3:a:redhat:libvirt:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: redhat
    product: libvirt
    shodan-query: title:"Libvirt"
  tags: libvirt,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "# HELP"
          - "libvirt_"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204fe7c82ef8d0a11729ebc8036bfa41beb932781642495d672c8e16062270fb6b022100fa3341820ffba61d0a1dcf3b945266ce0099fffa93bf2422ddb30e810315d428:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_libvirt-exporter-metrics-libvirt-exporter-metrics.yaml`](../../pocs/2025/2025_libvirt-exporter-metrics-libvirt-exporter-metrics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/libvirt-exporter-metrics.yaml
- https://github.com/Tinkoff/libvirt-exporter
- https://medium.com/btech-engineering/prometheus-libvirt-exporter-af02925ee6d6
- https://github.com/inovex/prometheus-libvirt-exporter
- https://discourse.charmhub.io/t/charmed-prometheus-libvirt-exporter-explanation-metrics/11370
- https://manpages.debian.org/unstable/prometheus-libvirt-exporter/prometheus-libvirt-exporter.1
- https://grafana.com/grafana/dashboards/13633-libvirt/
- https://hub.docker.com/r/bykva/libvirt-exporter
- https://github.com/kumina/libvirt_exporter
- https://snapcraft.io/prometheus-libvirt-exporter
- https://hub.docker.com/r/alekseizakharov/libvirt-exporter
