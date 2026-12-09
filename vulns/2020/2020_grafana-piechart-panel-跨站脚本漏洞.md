---
title: Grafana piechart-panel 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: grafana
product: Grafana
published: '2020-05-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pOfeLl1U-SkTuEMXEz1rkepCOhvBiRYrfNiKDS3vM5QdAtY81uk75tTIF2CDxty9MuMqJdeFG1wln7ia2U8C_dQIDPc
references:
- https://stack.chaitin.com/vuldb/detail/62e6907d-043c-44b9-a602-4a8e06e681b4
---

# Grafana piechart-panel 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pOfeLl1U-SkTuEMXEz1rkepCOhvBiRYrfNiKDS3vM5QdAtY81uk75tTIF2CDxty9MuMqJdeFG1wln7ia2U8C_dQIDPc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Grafana
- **收录日期**：2020-05-25
- **PoC 状态**：Not yet public

## 描述

Grafana是Grafana实验室的一套提供可视化监控界面的开源监控工具。该工具主要用于监控和分析Graphite、InfluxDB和Prometheus等。piechart-panel是其中的一个饼状图插件。 Grafana piechart-panel 1.5.0之前版本中的legend.ts文件存在跨站脚本漏洞。该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/62e6907d-043c-44b9-a602-4a8e06e681b4
