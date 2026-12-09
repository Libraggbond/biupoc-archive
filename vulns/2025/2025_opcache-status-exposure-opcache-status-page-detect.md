---
title: 'opcache-status-exposure: OPcache Status Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: OPcache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/opcache-status-exposure.yaml
biupoc_url: https://poc.biu.life/ti/GlcPeEU43pq8vdIf6UZeSUV5pOoqYdc3iZ6V3grBY6FSZw4A_sfj3LypAJNhGYkh38asWl2wjVXyi_43vDTEVBSM1CK2KA
references:
- https://www.acunetix.com/vulnerabilities/web/php-opcache-status-page-publicly-accessible/
- https://github.com/rlerdorf/opcache-status
- https://github.com/sobinge/nuclei-templates/blob/main/http/vulnerabilities/other/opcache-status-exposure.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/low/opcache-status-exposure.yaml
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-B8zS65mA
- https://www.acunetix.com/blog/releases/new-build-highlights-verified-vulnerabilities-checks-nagios-xi-rce-cisco-ise-xss/
- https://github.com/rlerdorf/opcache-status/blob/master/opcache.php
- https://www.php.net/manual/en/function.opcache-get-status.php
---

# opcache-status-exposure: OPcache Status Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GlcPeEU43pq8vdIf6UZeSUV5pOoqYdc3iZ6V3grBY6FSZw4A_sfj3LypAJNhGYkh38asWl2wjVXyi_43vDTEVBSM1CK2KA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：OPcache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OPcache status page was detected.

## PoC

```yaml
id: opcache-status-exposure

info:
  name: OPcache Status Page - Detect
  author: pdteam
  severity: medium
  description: OPcache status page was detected.
  reference:
    - https://www.php.net/manual/en/book.opcache.php
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 3
  tags: config,exposure,status,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/opcache-status/"
      - "{{BaseURL}}/php-opcache-status/"
      - "{{BaseURL}}/opcache-status/opcache.php"

    matchers:
      - type: word
        words:
          - "<th>opcache_enabled</th>"
          - "<th>opcache_hit_rate</th>"
        condition: and
        part: body
# digest: 4a0a00473045022100e5e34bf302b2f81d22be93c50dd94efa0bfb7faa36288c45426fecb021f8ee4c02207f44a0770b2e5419a58225b71d3bb53affde1545a0d2c98a29ad7b0962f9c2df:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_opcache-status-exposure-opcache-status-page-detect.yaml`](../../pocs/2025/2025_opcache-status-exposure-opcache-status-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/opcache-status-exposure.yaml
- https://www.acunetix.com/vulnerabilities/web/php-opcache-status-page-publicly-accessible/
- https://github.com/rlerdorf/opcache-status
- https://github.com/sobinge/nuclei-templates/blob/main/http/vulnerabilities/other/opcache-status-exposure.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/low/opcache-status-exposure.yaml
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-B8zS65mA
- https://www.acunetix.com/blog/releases/new-build-highlights-verified-vulnerabilities-checks-nagios-xi-rce-cisco-ise-xss/
- https://github.com/rlerdorf/opcache-status/blob/master/opcache.php
- https://www.php.net/manual/en/function.opcache-get-status.php
