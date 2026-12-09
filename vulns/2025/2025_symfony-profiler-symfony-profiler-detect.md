---
title: 'symfony-profiler: Symfony Profiler - Detect'
cve: ''
severity: 高危
type: ''
vendor: sensiolabs
product: symfony profiler
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-profiler.yaml
biupoc_url: https://poc.biu.life/ti/eZdAW86jxXsqa5wLLNQFms--5di1xOmAQnbzhAGg66ix4cbZU5XQqccVp8NgsXCNcd0goYjifWMS
references:
- https://symfony.com/doc/current/profiler.html
- https://symfony.com/doc/current/testing/profiling.html
- https://symfonycasts.com/screencast/symfony5/profiler
- https://infosecwriteups.com/how-i-was-able-to-find-multiple-vulnerabilities-of-a-symfony-web-framework-web-application-2b82cd5de144
- https://inspector.dev/ultimate-guide-to-symfony-profiler/
- https://medium.com/@p.ra.dee.p_0xx01/bug-multiple-vulnerabilities-in-symfony-profiler-debug-mode-a81c385c9728
- https://github.com/intigriti/misconfig-mapper-docs/blob/gitbook/services/symfony-php/symfony-profiler-enabled.md
- https://www.ionix.io/blog/cve-2024-50340-remote-access-to-symfony-profiler/
- https://synacktiv.com/en/publications/looting-symfony-with-eos
- https://www.acunetix.com/vulnerabilities/web/symfony-profiler-open/
---

# symfony-profiler: Symfony Profiler - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eZdAW86jxXsqa5wLLNQFms--5di1xOmAQnbzhAGg66ix4cbZU5XQqccVp8NgsXCNcd0goYjifWMS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：symfony profiler
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Symfony profiler was detected.

## PoC

```yaml
id: symfony-profiler

info:
  name: Symfony Profiler - Detect
  author: pdteam
  severity: high
  description: Symfony profiler was detected.
  reference:
    - https://symfony.com/doc/current/profiler.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:sensiolabs:symfony:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.html:"symfony Profiler"
    product: symfony
    vendor: sensiolabs
  tags: config,exposure,symfony,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/app_dev.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/index.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/index_dev.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/dev.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/debug.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/_debug/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/web/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/public/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/frontend_dev.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/backend_dev.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/api_dev.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/app.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/app_test.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/test.php/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/symfony/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/debug/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/dev/_profiler/empty/search/results?limit=10"
      - "{{BaseURL}}/profiler/empty/search/results?limit=10"

    stop-at-first-match: true
    matchers:
      - type: word
        part: body
        words:
          - "Symfony Profiler"
          - "<title>Profiler</title>"
          - "Symfony-Debug-Toolbar"
# digest: 4a0a0047304502201c7d3ddc97ea3783e7657486adcc8a622cfc19cd57c0f1b5f98e88b28d473d21022100e0773cfaf928db4faf222ca70d68102a7a8dee94b203a58efe096a7ba19ff2d2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_symfony-profiler-symfony-profiler-detect.yaml`](../../pocs/2025/2025_symfony-profiler-symfony-profiler-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-profiler.yaml
- https://symfony.com/doc/current/profiler.html
- https://symfony.com/doc/current/testing/profiling.html
- https://symfonycasts.com/screencast/symfony5/profiler
- https://infosecwriteups.com/how-i-was-able-to-find-multiple-vulnerabilities-of-a-symfony-web-framework-web-application-2b82cd5de144
- https://inspector.dev/ultimate-guide-to-symfony-profiler/
- https://medium.com/@p.ra.dee.p_0xx01/bug-multiple-vulnerabilities-in-symfony-profiler-debug-mode-a81c385c9728
- https://github.com/intigriti/misconfig-mapper-docs/blob/gitbook/services/symfony-php/symfony-profiler-enabled.md
- https://www.ionix.io/blog/cve-2024-50340-remote-access-to-symfony-profiler/
- https://synacktiv.com/en/publications/looting-symfony-with-eos
- https://www.acunetix.com/vulnerabilities/web/symfony-profiler-open/
