---
title: 'squid-analysis-report-generator: Squid Analysis Report Generator'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Squid Analysis Report Generator
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/squid-analysis-report-generator.yaml
biupoc_url: https://poc.biu.life/ti/yI-Va9SFHRN4tiMzSanOIfkaFU_OzlMzlY6tEouEzVMo_KLpw42DBvz2RTKKi3wGx19GP6xLVSkIuySLNLXGy1EPmiN3OUee
references:
- https://sourceforge.net/projects/sarg/
- https://www.ipfire.org/docs/addons/sarg
- https://www.tecmint.com/sarg-squid-analysis-report-generator-and-internet-bandwidth-monitoring-tool/
- https://linux.die.net/man/1/sarg
- https://www.squid-cache.org/Misc/log-analysis.dyn
- http://sarg.sourceforge.net/
- https://www.exploit-db.com/exploits/42993
- https://squidanalyzer.darold.net/
---

# squid-analysis-report-generator: Squid Analysis Report Generator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yI-Va9SFHRN4tiMzSanOIfkaFU_OzlMzlY6tEouEzVMo_KLpw42DBvz2RTKKi3wGx19GP6xLVSkIuySLNLXGy1EPmiN3OUee) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Squid Analysis Report Generator
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SARG is an open source tool that allows you to analyse the squid log files and generates beautiful reports in HTML format with information about users, IP addresses, top accessed sites, total bandwidth usage, elapsed time, downloads, access denied websites, daily reports, weekly reports and monthly reports.

## PoC

```yaml
id: squid-analysis-report-generator

info:
  name: Squid Analysis Report Generator
  author: geeknik
  severity: high
  description: SARG is an open source tool that allows you to analyse the squid log files and generates beautiful reports in HTML format with information about users, IP addresses, top accessed sites, total bandwidth usage, elapsed time, downloads, access denied websites, daily reports, weekly reports and monthly reports.
  reference:
    - https://sourceforge.net/projects/sarg/
  metadata:
    max-request: 1
  tags: sarg,exposure,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Squid User Access Report"
          - "Squid User's Access Report"
        condition: or

      - type: word
        part: body
        words:
          - "<td>Daily reports"
          - "FILE/PERIOD"
        condition: or

    extractors:
      - type: regex
        part: body
        regex:
          - sarg-[0-99].[0-99].[0-99]
# digest: 4b0a00483046022100d192a1425676ab5c06d774ddb95882fe22f2d0aa28afb5cb80ec908996d730d902210083c161f8d7ef5f386432454b3c84f3399d5bcb9fbe6f14d411a3a483b03ecfa1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_squid-analysis-report-generator-squid-analysis-report-generator.yaml`](../../pocs/2025/2025_squid-analysis-report-generator-squid-analysis-report-generator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/squid-analysis-report-generator.yaml
- https://sourceforge.net/projects/sarg/
- https://www.ipfire.org/docs/addons/sarg
- https://www.tecmint.com/sarg-squid-analysis-report-generator-and-internet-bandwidth-monitoring-tool/
- https://linux.die.net/man/1/sarg
- https://www.squid-cache.org/Misc/log-analysis.dyn
- http://sarg.sourceforge.net/
- https://www.exploit-db.com/exploits/42993
- https://squidanalyzer.darold.net/
