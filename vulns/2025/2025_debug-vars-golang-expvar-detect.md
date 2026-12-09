---
title: 'debug-vars: Golang Expvar - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Golang
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/debug-vars.yaml
biupoc_url: https://poc.biu.life/ti/DVZ5MHJfnORR82tYHaQAqel-syn-xIkG9xXcfuWD64msMXixNeY_21FBm-4_pdN_yIACVKYjQH4
references:
- https://www.sysdig.com/blog/golang-expvar-custom-metrics
- https://learn.netdata.cloud/docs/collecting-metrics/collectors/applications/go-applications-expvar
- https://go.dev/src/expvar/expvar.go
- https://github.com/divan/expvarmon
- https://www.mikeperham.com/2014/12/17/expvar-metrics-for-golang/
- https://pkg.go.dev/expvar
- https://www.akto.io/test/golang-expvar-information-disclosure
- https://www.opsdash.com/blog/golang-app-monitoring-statsd-expvar-prometheus.html
- https://medium.com/@piotrrojek/monitoring-apps-with-expvar-and-go-6d314267ee9f
- https://matoski.com/article/golang-expvar-metrics/
---

# debug-vars: Golang Expvar - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DVZ5MHJfnORR82tYHaQAqel-syn-xIkG9xXcfuWD64msMXixNeY_21FBm-4_pdN_yIACVKYjQH4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Golang
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Golang expvar function exposes multiple public variables via HTTP such as stack trace information and server operation counters.

## PoC

```yaml
id: debug-vars

info:
  name: Golang Expvar - Detect
  author: luqman
  severity: low
  description: Golang expvar function exposes multiple public variables via HTTP such as stack trace information and server operation counters.
  metadata:
    max-request: 1
  tags: go,debug,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/debug/vars"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"memstats":'
          - '"cmdline":'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402205506da8c713a09e77fc4d8978f6c43311e9fb738981a1202629cde0b6c4379bc02203f52a8d039d43914f825f4ce9709f0a63de4d72ac9df14f15bfe57c90d084111:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_debug-vars-golang-expvar-detect.yaml`](../../pocs/2025/2025_debug-vars-golang-expvar-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/debug-vars.yaml
- https://www.sysdig.com/blog/golang-expvar-custom-metrics
- https://learn.netdata.cloud/docs/collecting-metrics/collectors/applications/go-applications-expvar
- https://go.dev/src/expvar/expvar.go
- https://github.com/divan/expvarmon
- https://www.mikeperham.com/2014/12/17/expvar-metrics-for-golang/
- https://pkg.go.dev/expvar
- https://www.akto.io/test/golang-expvar-information-disclosure
- https://www.opsdash.com/blog/golang-app-monitoring-statsd-expvar-prometheus.html
- https://medium.com/@piotrrojek/monitoring-apps-with-expvar-and-go-6d314267ee9f
- https://matoski.com/article/golang-expvar-metrics/
