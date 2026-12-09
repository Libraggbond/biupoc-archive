---
title: 'dompdf-config: DomPDF - Configuration Page'
cve: ''
severity: 低危
type: ''
vendor: dompdf_project
product: DomPDF
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dompdf-config.yaml
biupoc_url: https://poc.biu.life/ti/cBf-DfaspjHd3PqBMpCLbA6MV5Xv9GqX9hw2RS6qhPdUcKBzhJ64m9b3_-zDtKGRcbX4hPiMbxbFH0SRV3zu
references:
- https://github.com/dompdf/dompdf
- https://github.com/barryvdh/laravel-dompdf
- https://github.com/barryvdh/laravel-dompdf/blob/master/config/dompdf.php
- https://stackoverflow.com/questions/37182619/i-cant-find-dompdf-config-inc-php-or-dompdf-config-custom-inc-php-for-setting
- https://spatie.be/docs/laravel-pdf/v2/drivers/using-the-dompdf-driver
- https://laraveldaily.com/post/laravel-dompdf-add-page-numbers
- https://laravel-news.com/package/barryvdh-laravel-dompdf
- https://github.com/exponentcms/dompdf/blob/master/dompdf_config.inc.php
- https://packagist.org/packages/barryvdh/laravel-dompdf
- https://benjamincrozat.com/laravel-dompdf
---

# dompdf-config: DomPDF - Configuration Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cBf-DfaspjHd3PqBMpCLbA6MV5Xv9GqX9hw2RS6qhPdUcKBzhJ64m9b3_-zDtKGRcbX4hPiMbxbFH0SRV3zu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：DomPDF
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

DOMPDF Configuration page was detected, which contains paths, library versions and other potentially sensitive information

## PoC

```yaml
id: dompdf-config

info:
  name: DomPDF - Configuration Page
  author: kazet
  severity: low
  description: |
    DOMPDF Configuration page was detected, which contains paths, library versions and other potentially sensitive information
  classification:
    cwe-id: CWE-200
    cpe: cpe:2.3:a:dompdf_project:dompdf:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 6
    fofa-query: title="dompdf - The PHP 5 HTML to PDF Converter"
    product: dompdf
    vendor: dompdf_project
  tags: config,exposure,dompdf,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/www/setup.php"
      - "{{BaseURL}}/dompdf/dompdf/www/setup.php"
      - "{{BaseURL}}/js/dompdf/www/setup.php"
      - "{{BaseURL}}/portal/application/libraries/dompdf/www/setup.php"
      - "{{BaseURL}}/sites/all/libraries/dompdf/www/setup.php"
      - "{{BaseURL}}/vendor/dompdf/dompdf/www/setup.php"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'HTML to PDF Converter</title>'
          - '<td class="title">DOMPDF_PDF_BACKEND</td>'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022013a3e6473cee1de1146b920ee4930ce161fe2964a5bcca4b869726733df8e741022024670bd41976c73f14d77e4e07384629e03da87d4091edd1bb7c072be22b21a3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dompdf-config-dompdf-configuration-page.yaml`](../../pocs/2025/2025_dompdf-config-dompdf-configuration-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dompdf-config.yaml
- https://github.com/dompdf/dompdf
- https://github.com/barryvdh/laravel-dompdf
- https://github.com/barryvdh/laravel-dompdf/blob/master/config/dompdf.php
- https://stackoverflow.com/questions/37182619/i-cant-find-dompdf-config-inc-php-or-dompdf-config-custom-inc-php-for-setting
- https://spatie.be/docs/laravel-pdf/v2/drivers/using-the-dompdf-driver
- https://laraveldaily.com/post/laravel-dompdf-add-page-numbers
- https://laravel-news.com/package/barryvdh-laravel-dompdf
- https://github.com/exponentcms/dompdf/blob/master/dompdf_config.inc.php
- https://packagist.org/packages/barryvdh/laravel-dompdf
- https://benjamincrozat.com/laravel-dompdf
