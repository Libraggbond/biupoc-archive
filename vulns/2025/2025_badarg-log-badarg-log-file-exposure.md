---
title: 'badarg-log: Badarg Log File Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: badarg log
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/badarg-log.yaml
biupoc_url: https://poc.biu.life/ti/YosRJNdfox2tqZXoc_XQ0DY0lIe3IVIsai6rjSaAv9Mzt74VDAqKQdM3m0m14OO3VYA2i8GbIfM
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/badarg-log.yaml
- https://raw.githubusercontent.com/maurosoria/dirsearch/master/db/dicc.txt
- https://www.abuseipdb.com/check/162.240.111.156
- https://github.com/rabbitmq/rabbitmq-server/issues/1985
- https://stackoverflow.com/questions/42661763/rabbitmq-server-start-error
---

# badarg-log: Badarg Log File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YosRJNdfox2tqZXoc_XQ0DY0lIe3IVIsai6rjSaAv9Mzt74VDAqKQdM3m0m14OO3VYA2i8GbIfM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：badarg log
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Badarg log file was exposed.

## PoC

```yaml
id: badarg-log

info:
  name: Badarg Log File Exposure
  author: Hardik-Solanki
  severity: low
  description: Badarg log file was exposed.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
    - https://www.erlang.org/doc/reference_manual/errors.html
  metadata:
    verified: true
    max-request: 1
    github-query: filename:badarg.log
  tags: exposure,badarg,log,debug,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.badarg.log"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Special kernel symbols:'
          - 'Kernel executable memory footprint:'
          - 'badarg'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402202800e63e03a837b47aa9c5d9ba6bcec0205fc96f883ea872919f0e7907b5b76402204f0e3fac5fa05f35a36a85cbb3f89ff91e1b449d33488230b238d33f4941a86e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_badarg-log-badarg-log-file-exposure.yaml`](../../pocs/2025/2025_badarg-log-badarg-log-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/badarg-log.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/badarg-log.yaml
- https://raw.githubusercontent.com/maurosoria/dirsearch/master/db/dicc.txt
- https://www.abuseipdb.com/check/162.240.111.156
- https://github.com/rabbitmq/rabbitmq-server/issues/1985
- https://stackoverflow.com/questions/42661763/rabbitmq-server-start-error
