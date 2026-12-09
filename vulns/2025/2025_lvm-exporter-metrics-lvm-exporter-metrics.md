---
title: 'lvm-exporter-metrics: LVM Exporter Metrics'
cve: ''
severity: 低危
type: ''
vendor: ''
product: lvm-exporter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lvm-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/_uGzYVv8V7mygil-I55S_2rVfOd3OxXWf2o9dToNBugmK2MBITMqhNf5TksDl8vCo8CXsD2Hbao
references:
- https://github.com/hansmi/prometheus-lvm-exporter
- https://github.com/randohm/lvm_exporter
- https://github.com/rajaSahil/lvm-exporter
- https://github.com/orimarti/prometheus-lvm-exporter
- https://packages.gentoo.org/packages/app-metrics/prometheus-lvm-exporter
- https://raw.githubusercontent.com/prometheus-community/node-exporter-textfile-collector-scripts/master/lvm-prom-collector
---

# lvm-exporter-metrics: LVM Exporter Metrics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_uGzYVv8V7mygil-I55S_2rVfOd3OxXWf2o9dToNBugmK2MBITMqhNf5TksDl8vCo8CXsD2Hbao) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：lvm-exporter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

LVM Exporter Metrics is exposed.

## PoC

```yaml
id: lvm-exporter-metrics

info:
  name: LVM Exporter Metrics
  author: DhiyaneshDk
  severity: low
  description: LVM Exporter Metrics is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"LVM Exporter"
  tags: lvm,exposure,debug,misconfig,vuln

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

      - type: word
        part: body
        words:
          - "lvm_"

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210083720c69da77cc4b691f5c5bcea61f70e5216d05f9b7c94f99d987879779c1b402210089f7da832b2ea3cbd8278e0d86de468bb485fa635015666881851c33ca0dbf21:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lvm-exporter-metrics-lvm-exporter-metrics.yaml`](../../pocs/2025/2025_lvm-exporter-metrics-lvm-exporter-metrics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lvm-exporter-metrics.yaml
- https://github.com/hansmi/prometheus-lvm-exporter
- https://github.com/randohm/lvm_exporter
- https://github.com/rajaSahil/lvm-exporter
- https://github.com/orimarti/prometheus-lvm-exporter
- https://packages.gentoo.org/packages/app-metrics/prometheus-lvm-exporter
- https://raw.githubusercontent.com/prometheus-community/node-exporter-textfile-collector-scripts/master/lvm-prom-collector
