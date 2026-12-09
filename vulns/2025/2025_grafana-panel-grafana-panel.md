---
title: 'grafana-panel: Grafana Panel'
cve: ''
severity: 低危
type: ''
vendor: grafana
product: Grafana Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/grafana-detect.yaml
biupoc_url: https://poc.biu.life/ti/VQZkCLsgzJrDKP-2RzbK03FDe6EjkMCY2-nMaBbXDomBAqMz5RTh-C7AiKNG
references:
- https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/
- https://grafana.com/grafana/plugins/panel-plugins/
- https://grafana.com/developers/plugin-tools/tutorials/build-a-panel-plugin
- https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/panel-overview/
- https://github.com/grafana/grafana
- https://github.com/grafana/grafana-plugin-examples
- https://grafana.com/grafana/plugins/vonage-status-panel/
- https://play.grafana.org/
- https://grafana.com/grafana/dashboards/
- https://github.com/blueswen/grafana-organization-panel
---

# grafana-panel: Grafana Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VQZkCLsgzJrDKP-2RzbK03FDe6EjkMCY2-nMaBbXDomBAqMz5RTh-C7AiKNG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Grafana Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Grafana panel was detected.fofa: app="Grafana"

## PoC

```yaml
id: grafana-panel

info:
  name: Grafana Panel
  author: organiccrap
  severity: info
  verified: true
  description: |-
    Grafana panel was detected.
    fofa: app="Grafana"
  tags: grafana,panel
  created: 2023/06/14

rules:
  r0:
    request:
      method: GET
      path: /login
    expression: response.status == 200 && response.body.bcontains(b'<title>Grafana</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_grafana-panel-grafana-panel.yaml`](../../pocs/2025/2025_grafana-panel-grafana-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/grafana-detect.yaml
- https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/
- https://grafana.com/grafana/plugins/panel-plugins/
- https://grafana.com/developers/plugin-tools/tutorials/build-a-panel-plugin
- https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/panel-overview/
- https://github.com/grafana/grafana
- https://github.com/grafana/grafana-plugin-examples
- https://grafana.com/grafana/plugins/vonage-status-panel/
- https://play.grafana.org/
- https://grafana.com/grafana/dashboards/
- https://github.com/blueswen/grafana-organization-panel
