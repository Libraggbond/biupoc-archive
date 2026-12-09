---
title: 'cacti-log-exposure: Cacti Log - Exposure'
cve: ''
severity: 中危
type: ''
vendor: cacti
product: cacti-log-exposure
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/cacti-log-exposure.yaml
biupoc_url: https://poc.biu.life/ti/6HzEUsAYogSp34Q7BkW-A0FqitwQs_VFyKZRzn8FPIhDKXxe_LEQg2FCjnWTYTPXTaFWaHdwYZQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/cacti-log-exposure_28595
- https://github.com/projectdiscovery/nuclei-templates/pull/14833
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20945534781
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/tree/cacti-log-exposure
- https://cve.imfht.com/poc_detail/85096676a0aa86ed969f9382dc37b6011dd01cef
---

# cacti-log-exposure: Cacti Log - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6HzEUsAYogSp34Q7BkW-A0FqitwQs_VFyKZRzn8FPIhDKXxe_LEQg2FCjnWTYTPXTaFWaHdwYZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cacti-log-exposure
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Exposed Cacti log files (cacti.log) were detected. These files contain system statistics, error messages, and potentially sensitive information. They can also be used in log poisoning attacks.

## PoC

```yaml
id: cacti-log-exposure

info:
  name: Cacti Log - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Exposed Cacti log files (cacti.log) were detected. These files contain system statistics, error messages, and potentially sensitive information. They can also be used in log poisoning attacks.
  reference:
    - https://docs.cacti.net/Cacti-Log.md
  metadata:
    max-request: 4
    vendor: cacti
    product: cacti
    shodan-query:
      - http.title:"login to cacti"
      - http.title:"cacti"
      - http.favicon.hash:"-1797138069"
    fofa-query:
      - icon_hash="-1797138069"
      - title="cacti"
      - title="login to cacti"
    google-query:
      - intitle:"cacti"
      - intitle:"login to cacti"
  tags: cacti,log,exposure,file,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cacti/log/cacti.log"
      - "{{BaseURL}}/log/cacti.log"
      - "{{BaseURL}}/cacti.log"
      - "{{BaseURL}}/include/cacti.log"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '(?i)SYSTEM STATS: Time:'
          - '(?i)POLLER: Poller\['
          - '(?i)Cacti\[[0-9]+\]'
          - '(?i)CMDPHP:'

      - type: word
        part: body
        words:
          - "SYSTEM STATS"
          - "Method:"
          - "Processes:"
          - "Threads:"
          - "Hosts:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022074bd0bc778fb66d81bf880ed467ee9e72648cc985fd17a24c569e334c47b4597022100e750b7e184235ea986d7a6ee2fead3fc81b1ed197dc7d2a3b4ef0d44eb966033:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_cacti-log-exposure-cacti-log-exposure.yaml`](../../pocs/2026/2026_cacti-log-exposure-cacti-log-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/cacti-log-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/cacti-log-exposure_28595
- https://github.com/projectdiscovery/nuclei-templates/pull/14833
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20945534781
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/tree/cacti-log-exposure
- https://cve.imfht.com/poc_detail/85096676a0aa86ed969f9382dc37b6011dd01cef
