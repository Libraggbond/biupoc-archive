---
title: 'ezservermonitor-exposure: eZ Server Monitor - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: eZ Server Monitor
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ezservermonitor-exposure.yaml
biupoc_url: https://poc.biu.life/ti/VG3L5CdPTLBBoIaHEAY4GxCl01uvDqWXg45J2wmH2Tncjm3v6BR2fIk7xua6lkHDqK3GVkLvGuyDMCowoTiYHPQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/ez-server-monitor-exposure_28703
- https://www.ezservermonitor.com/
- https://github.com/shevabam/ezservermonitor-web
- https://github.com/shevabam/ezservermonitor-sh
- https://cve.imfht.com/poc_detail/4b52aa5adf6b4a611589899d1435beecb02b1fb2?lang=en
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://www.themoderncoder.com/raspberry-pi-monitoring-with-ez-server-monitor/
- https://medevel.com/ez-server-monitor-esm/
- https://blog.adafruit.com/2017/09/01/ez-server-monitor-is-a-simple-lightweight-dashboard-for-monitoring-linux-installations/
---

# ezservermonitor-exposure: eZ Server Monitor - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VG3L5CdPTLBBoIaHEAY4GxCl01uvDqWXg45J2wmH2Tncjm3v6BR2fIk7xua6lkHDqK3GVkLvGuyDMCowoTiYHPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：eZ Server Monitor
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed eZ Server Monitor instances that revealed sensitive server information, including hostname, OS, kernel version, CPU details, memory usage, disk space, network interfaces with IP addresses, service status, and user login history.

## PoC

```yaml
id: ezservermonitor-exposure

info:
  name: eZ Server Monitor - Exposure
  author: pussycat0x
  severity: low
  description: |
    Detected exposed eZ Server Monitor instances that revealed sensitive server information, including hostname, OS, kernel version, CPU details, memory usage, disk space, network interfaces with IP addresses, service status, and user login history.
  reference:
    - https://github.com/shevabam/ezservermonitor-web
    - https://www.ezservermonitor.com/esm-web/features
  metadata:
    verified: true
    max-request: 4
    shodan-query: title:"eZ Server Monitor"
    fofa-query: title="eZ Server Monitor"
  tags: misconfig,exposure,ezservermonitor,monitoring,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/"
      - "{{BaseURL}}/esm/"
      - "{{BaseURL}}/monitoring/"
      - "{{BaseURL}}/ezservermonitor/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>eZ Server Monitor"
          - "eZ Server Monitor - v"
        condition: and

      - type: word
        part: body
        words:
          - "web/css/frontend.css"
          - '<span class="icon-gauge"></span>eSM'
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: version
        part: body
        group: 1
        regex:
          - 'eZ Server Monitor - v([0-9.]+)'
# digest: 4a0a00473045022077d9ab0705c759db3f3b75825847131be838d57964a3e8232ac873e1ea78402d0221008a765c15d878400e5bf9757a937dac348fcee96ea98b31c01aadb084af9dcf0a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ezservermonitor-exposure-ez-server-monitor-exposure.yaml`](../../pocs/2026/2026_ezservermonitor-exposure-ez-server-monitor-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ezservermonitor-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/ez-server-monitor-exposure_28703
- https://www.ezservermonitor.com/
- https://github.com/shevabam/ezservermonitor-web
- https://github.com/shevabam/ezservermonitor-sh
- https://cve.imfht.com/poc_detail/4b52aa5adf6b4a611589899d1435beecb02b1fb2?lang=en
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://www.themoderncoder.com/raspberry-pi-monitoring-with-ez-server-monitor/
- https://medevel.com/ez-server-monitor-esm/
- https://blog.adafruit.com/2017/09/01/ez-server-monitor-is-a-simple-lightweight-dashboard-for-monitoring-linux-installations/
