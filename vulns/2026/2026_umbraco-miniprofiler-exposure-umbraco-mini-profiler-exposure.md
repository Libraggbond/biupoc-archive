---
title: 'umbraco-miniprofiler-exposure: Umbraco Mini Profiler - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Umbraco Mini Profiler
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/umbraco-miniprofiler-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ceIGCiNiRhEkcW9Vmtf4AJM8puFgo7lI1nM_7fTYZzrsv_2ut5ttL9LrqbmMXQC9ASLP7EOUu6_b1I7nJsO2FJIQr77WLQE
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/umbraco-miniprofiler-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/umbraco-mini-profiler-exposure_28668
- https://cve.imfht.com/poc_detail/f41ff465fa52e841e8c95a05452b7ed1a0d13d6c
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://umbraco.com/blog/security-advisory-10th-december-2019/
- https://docs.umbraco.com/umbraco-cms/13.latest/fundamentals/code/debugging
---

# umbraco-miniprofiler-exposure: Umbraco Mini Profiler - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ceIGCiNiRhEkcW9Vmtf4AJM8puFgo7lI1nM_7fTYZzrsv_2ut5ttL9LrqbmMXQC9ASLP7EOUu6_b1I7nJsO2FJIQr77WLQE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Umbraco Mini Profiler
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected the exposure of the MiniProfiler debugging interface in Umbraco CMS. When exposed, it can reveal sensitive information including SQL queries, execution times, stack traces, and internal application details.

## PoC

```yaml
id: umbraco-miniprofiler-exposure

info:
  name: Umbraco Mini Profiler - Exposure
  author: theamanrawat
  severity: low
  description: |
    Detected the exposure of the MiniProfiler debugging interface in Umbraco CMS. When exposed, it can reveal sensitive information including SQL queries, execution times, stack traces, and internal application details.
  reference:
    - https://miniprofiler.com/
    - https://umbraco.com/
  metadata:
    shodan-query: http.title:"Umbraco"
    fofa-query: title="Umbraco"
  tags: umbraco,miniprofiler,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/mini-profiler-resources/results"
      - "{{BaseURL}}/umbraco/mini-profiler-resources/results"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "StartupProfiler"
          - "var profiler ="
          - '"DurationMilliseconds"'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e7617e6cd793f08fa24b61ebe7184097eee7c8e3971ae10981ca17f363a421ba022100c0e3a3c6a6ecb2aff2b157310e95052838193a3ebcabc080e9fb0f81225bcc7a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_umbraco-miniprofiler-exposure-umbraco-mini-profiler-exposure.yaml`](../../pocs/2026/2026_umbraco-miniprofiler-exposure-umbraco-mini-profiler-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/umbraco-miniprofiler-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/umbraco-miniprofiler-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/umbraco-mini-profiler-exposure_28668
- https://cve.imfht.com/poc_detail/f41ff465fa52e841e8c95a05452b7ed1a0d13d6c
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://umbraco.com/blog/security-advisory-10th-december-2019/
- https://docs.umbraco.com/umbraco-cms/13.latest/fundamentals/code/debugging
