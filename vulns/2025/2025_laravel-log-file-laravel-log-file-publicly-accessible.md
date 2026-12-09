---
title: 'laravel-log-file: Laravel log file publicly accessible'
cve: ''
severity: 高危
type: ''
vendor: laravel
product: Laravel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/laravel-log-file.yaml
biupoc_url: https://poc.biu.life/ti/Z9Id1MvzTXkoSiWymrsYyy1u9YYqcQzMWjH7Cbt0SvAyuUz7mWe9k8rnKfSQTbnYZm3se_hem_DY7ItPgEALDvTBmWKHmg
references:
- https://www.acunetix.com/vulnerabilities/web/laravel-log-file-publicly-accessible/
- https://stackoverflow.com/questions/54458629/log-laravel-is-publicly-accessible
- https://beaglesecurity.com/blog/vulnerability/laravel-log-file-publicly-accessible.html
- https://medium.com/@anshubind89/the-day-i-found-a-public-laravel-log-viewer-and-why-it-could-have-exposed-an-entire-hospital-e9eeb2e3f6c3
- https://www.tenable.com/plugins/was/98943
- https://laracasts.com/discuss/channels/laravel/is-it-possible-to-access-laravellog-from-a-public-domain-url
- https://nvd.nist.gov/vuln/detail/CVE-2024-29291
- https://www.exploit-db.com/exploits/52000
- https://github.com/opcodesio/log-viewer
- https://stackshield.io/security-checks/fix-sensitive-files-exposure
---

# laravel-log-file: Laravel log file publicly accessible

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z9Id1MvzTXkoSiWymrsYyy1u9YYqcQzMWjH7Cbt0SvAyuUz7mWe9k8rnKfSQTbnYZm3se_hem_DY7ItPgEALDvTBmWKHmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Laravel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The log file of this Laravel web app might reveal details on the inner workings of the app, possibly even tokens, credentials or personal information.

## PoC

```yaml
id: laravel-log-file

info:
  name: Laravel log file publicly accessible
  author: sheikhrishad,geeknik
  severity: high
  description: The log file of this Laravel web app might reveal details on the inner workings of the app, possibly even tokens, credentials or personal information.
  reference:
    - https://laravel.com/docs/master/logging
  metadata:
    max-request: 1
  tags: laravel,logs,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/storage/logs/laravel.log"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "InvalidArgumentException"
          - "local.ERROR"
          - "ErrorException"
          - "syntax error"
        condition: or

      - type: word
        part: header
        words:
          - "text/plain"
          - "text/x-log"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022013d8ea6e1932825d2bb50407b71a6ac17d3bdfb9c5c33563861f527457e2097c022100e072b0d78a05a8ac2e395ddd05a0a2610d37758893e58c0b6e5f1b27030628e3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_laravel-log-file-laravel-log-file-publicly-accessible.yaml`](../../pocs/2025/2025_laravel-log-file-laravel-log-file-publicly-accessible.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/laravel-log-file.yaml
- https://www.acunetix.com/vulnerabilities/web/laravel-log-file-publicly-accessible/
- https://stackoverflow.com/questions/54458629/log-laravel-is-publicly-accessible
- https://beaglesecurity.com/blog/vulnerability/laravel-log-file-publicly-accessible.html
- https://medium.com/@anshubind89/the-day-i-found-a-public-laravel-log-viewer-and-why-it-could-have-exposed-an-entire-hospital-e9eeb2e3f6c3
- https://www.tenable.com/plugins/was/98943
- https://laracasts.com/discuss/channels/laravel/is-it-possible-to-access-laravellog-from-a-public-domain-url
- https://nvd.nist.gov/vuln/detail/CVE-2024-29291
- https://www.exploit-db.com/exploits/52000
- https://github.com/opcodesio/log-viewer
- https://stackshield.io/security-checks/fix-sensitive-files-exposure
