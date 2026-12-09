---
title: 'wordpress-debug-log: WordPress Debug Log - Exposure'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: wordpressdebuglog
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-debug-log.yaml
biupoc_url: https://poc.biu.life/ti/WZsTpmOYH2amh1aXKZzDUBV1QQpwusuRyKt3l3I8IcrnuTDVhEDzrzPaQXaqWkO_J6TIHETSgemX2BhyiN-SIXeEPvjQ
references:
- https://infosecwriteups.com/cve-2024-44000-wordpress-debug-log-exposure-leading-to-session-cookie-hijacking-afcfada02c44
- https://www.acunetix.com/vulnerabilities/web/wordpress-debug-mode/
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-debug-log-exposure_27436
- https://docs.escape.tech/documentation/platform/vulnerabilities/wordpress_debug_log/
- https://developer.wordpress.org/advanced-administration/debug/debug-wordpress/
- https://help.dreamhost.com/hc/en-us/articles/360029327771-Enabling-the-WordPress-Debug-log
- https://wpscan.com/blog/wordpress-debug-log-files/
- https://wordpress.org/support/topic/debug-log-31/
- https://hackerone.com/reports/2122938
- https://inspectwp.com/en/knowledge-base/how-to-secure-wordpress-debug-log
---

# wordpress-debug-log: WordPress Debug Log - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WZsTpmOYH2amh1aXKZzDUBV1QQpwusuRyKt3l3I8IcrnuTDVhEDzrzPaQXaqWkO_J6TIHETSgemX2BhyiN-SIXeEPvjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：wordpressdebuglog
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Wordpress debug log.

## PoC

```yaml
id: wordpress-debug-log

info:
  name: WordPress Debug Log - Exposure
  author: geraldino2,dwisiswant0,philippedelteil,FLX
  severity: low
  description: Exposed Wordpress debug log.
  metadata:
    max-request: 4
  tags: wp,wordpress,log,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/{{paths}}/debug.log"

    payloads:
      paths:
        - 'wp-content'
        - 'wordpress'
        - 'wp'
        - 'blog'

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 3
    max-size: 5000
    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'regex("[[0-9]{2}-[a-zA-Z]{3}-[0-9]{4} [0-9]{2}:[0-9]{2}:[0-9]{2} [A-Z]{3}] PHP", body)'
          - 'contains_any(body, "PHP Warning:", "PHP Notice:", "Undefined array", "Undefined variable")'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - to_string(content_length)+ " bytes"
# digest: 4a0a00473045022069dce4335e03798de78ad04b77cb88b556f6d97dfefd4c5971e9e32657e2e373022100f882e6d7b607d53f86adc830ae0148f8d5579a772a82401a43621ea8be45a0c2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-debug-log-wordpress-debug-log-exposure.yaml`](../../pocs/2025/2025_wordpress-debug-log-wordpress-debug-log-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-debug-log.yaml
- https://infosecwriteups.com/cve-2024-44000-wordpress-debug-log-exposure-leading-to-session-cookie-hijacking-afcfada02c44
- https://www.acunetix.com/vulnerabilities/web/wordpress-debug-mode/
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-debug-log-exposure_27436
- https://docs.escape.tech/documentation/platform/vulnerabilities/wordpress_debug_log/
- https://developer.wordpress.org/advanced-administration/debug/debug-wordpress/
- https://help.dreamhost.com/hc/en-us/articles/360029327771-Enabling-the-WordPress-Debug-log
- https://wpscan.com/blog/wordpress-debug-log-files/
- https://wordpress.org/support/topic/debug-log-31/
- https://hackerone.com/reports/2122938
- https://inspectwp.com/en/knowledge-base/how-to-secure-wordpress-debug-log
