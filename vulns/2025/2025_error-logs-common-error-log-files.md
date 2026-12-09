---
title: 'error-logs: Common Error Log Files'
cve: ''
severity: 低危
type: ''
vendor: ''
product: error-logs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/error-logs.yaml
biupoc_url: https://poc.biu.life/ti/r526zEm8X3nt_BC_UcD2gXTB67ighZANKGOmqOnuXH0WtPZ1qvrHU5y-iUZoG72oZpLeppaobT0
references:
- https://www.crowdstrike.com/en-us/cybersecurity-101/observability/error-logs/
- https://sematext.com/glossary/error-log/
- https://www.loggly.com/ultimate-guide/access-and-error-logs/
- https://www.xurrent.com/blog/log-file
- https://support.microsoft.com/en-us/topic/locate-error-logs-to-troubleshoot-a-problem-044bcd4e-cae8-4481-86bb-b53821047fce
- https://www.dataset.com/blog/apache-error-log-detail/
- https://last9.io/blog/error-logs-what-they-are-why-they-matter-and-how-to-use-them/
- https://info.edutec.hr/2025/08/16/access-logs-vs-error-logs/
- https://mariadb.com/docs/server/server-management/server-monitoring-logs/error-log
- https://rollbar.com/blog/error-logging-guide/
- https://graylog.org/post/server-log-files-in-a-nutshell/
---

# error-logs: Common Error Log Files

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r526zEm8X3nt_BC_UcD2gXTB67ighZANKGOmqOnuXH0WtPZ1qvrHU5y-iUZoG72oZpLeppaobT0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：error-logs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Error log files were exposed.

## PoC

```yaml
id: error-logs

info:
  name: Common Error Log Files
  author: geeknik,daffainfo,ELSFA7110,Hardik-Solanki
  severity: low
  description: Error log files were exposed.
  metadata:
    max-request: 29
  tags: logs,exposure,error,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/php_errors.log"
        - "/MyErrors.log"
        - "/admin/error.log"
        - "/admin/errors.log"
        - "/admin/log/error.log"
        - "/admin/logs/error.log"
        - "/admin/logs/errors.log"
        - "/application/logs/application.log"
        - "/application/logs/default.log"
        - "/config/error_log"
        - "/error.log"
        - "/error.txt"
        - "/error/error.log"
        - "/error_log"
        - "/error_log.txt"
        - "/errors.log"
        - "/errors.txt"
        - "/errors/errors.log"
        - "/errors_log"
        - "/log.log"
        - "/log.txt"
        - "/log/error.log"
        - "/log/errors.log"
        - "/logs.txt"
        - "/logs/error.log"
        - "/logs/errors.log"
        - "/routes/error_log"
        - "/{{Hostname}}/error.log"
        - "/{{Hostname}}/errors.log"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Segmentation Fault"
          - "coredump"
          - "Broken pipe"
          - "FastCGI sent in stderr"
          - "Fatal error:"
          - "Stack trace:"
        condition: or

      - type: dsl
        dsl:
          - "contains(tolower(header), 'content-type: text/plain') || contains(tolower(header), 'content-type: application/octet-stream') || !contains(tolower(header), 'content-type:')"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009422fd88ed74c47556fe2c4293182f43f2e20e783a035841b791067a18f5e78e022100821262b267f7305aeac334e919ab3755b271e9ab5b0d9fe601d7727d3768903f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_error-logs-common-error-log-files.yaml`](../../pocs/2025/2025_error-logs-common-error-log-files.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/error-logs.yaml
- https://www.crowdstrike.com/en-us/cybersecurity-101/observability/error-logs/
- https://sematext.com/glossary/error-log/
- https://www.loggly.com/ultimate-guide/access-and-error-logs/
- https://www.xurrent.com/blog/log-file
- https://support.microsoft.com/en-us/topic/locate-error-logs-to-troubleshoot-a-problem-044bcd4e-cae8-4481-86bb-b53821047fce
- https://www.dataset.com/blog/apache-error-log-detail/
- https://last9.io/blog/error-logs-what-they-are-why-they-matter-and-how-to-use-them/
- https://info.edutec.hr/2025/08/16/access-logs-vs-error-logs/
- https://mariadb.com/docs/server/server-management/server-monitoring-logs/error-log
- https://rollbar.com/blog/error-logging-guide/
- https://graylog.org/post/server-log-files-in-a-nutshell/
