---
title: 'access-log-file: Publicly accessible access-log file'
cve: ''
severity: 低危
type: ''
vendor: ''
product: access-log-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/access-log-file.yaml
biupoc_url: https://poc.biu.life/ti/_vXfDnS0-x6Fu8GPhpHj7uH-Dgn3mTEWjpmUlrg1L8DjJ62r__ildrhz3fA9VXZdlcDiFliikOwZch7i7LRJ
references:
- https://s4e.io/tools/publicly-accessible-access-log-exposure-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/access-log.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://cve.imfht.com/poc_detail/b8439dd7152efeed2a6089c7de1a44271eaad484
- https://www.acunetix.com/vulnerabilities/web/laravel-log-file-publicly-accessible/
- https://security.stackexchange.com/questions/108824/what-kind-of-misconfiguration-may-lead-to-publicly-accessible-webserver-logs
- https://beaglesecurity.com/blog/vulnerability/laravel-log-file-publicly-accessible.html
- https://stackoverflow.com/questions/54458629/log-laravel-is-publicly-accessible
---

# access-log-file: Publicly accessible access-log file

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_vXfDnS0-x6Fu8GPhpHj7uH-Dgn3mTEWjpmUlrg1L8DjJ62r__ildrhz3fA9VXZdlcDiFliikOwZch7i7LRJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：access-log-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Log file was exposed.

## PoC

```yaml
id: access-log-file

info:
  name: Publicly accessible access-log file
  author: sheikhrishad
  severity: low
  description: Log file was exposed.
  classification:
    cwe-id: CWE-219,CWE-552
  metadata:
    max-request: 4
  tags: logs,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/access.log"
      - "{{BaseURL}}/log/access.log"
      - "{{BaseURL}}/logs/access.log"
      - "{{BaseURL}}/application/logs/access.log"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"GET /'

      - type: word
        words:
          - "text/plain"
        part: header

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d36d690898f2a2f4dfb5137a30b65082573fe6871e91d44e67740b140ae600e7022100b1d689c14f6c231dfe7b9fd88d05bcb19ff1ebf3e56319b683702d40f2afeda7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_access-log-file-publicly-accessible-access-log-file.yaml`](../../pocs/2025/2025_access-log-file-publicly-accessible-access-log-file.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/access-log-file.yaml
- https://s4e.io/tools/publicly-accessible-access-log-exposure-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/access-log.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://cve.imfht.com/poc_detail/b8439dd7152efeed2a6089c7de1a44271eaad484
- https://www.acunetix.com/vulnerabilities/web/laravel-log-file-publicly-accessible/
- https://security.stackexchange.com/questions/108824/what-kind-of-misconfiguration-may-lead-to-publicly-accessible-webserver-logs
- https://beaglesecurity.com/blog/vulnerability/laravel-log-file-publicly-accessible.html
- https://stackoverflow.com/questions/54458629/log-laravel-is-publicly-accessible
