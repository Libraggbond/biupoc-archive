---
title: 'magento-debug-log-exposure: Magento Debug Log - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Magento Debug Log
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/magento-debug-log-exposure.yaml
biupoc_url: https://poc.biu.life/ti/JlMd82VhuKKJnP7d-77QcYj-WvRXYsydajrykudohe0dQ9tAJQhd-4Zs1h1fAP-3VzZshr1GFqxRDnI2o2tbDLxdTdQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/magento-debug-log-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/magento-debug-log-exposure_28625
- https://s4e.io/tools/magento-debug-log-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20838097206
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-15
---

# magento-debug-log-exposure: Magento Debug Log - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JlMd82VhuKKJnP7d-77QcYj-WvRXYsydajrykudohe0dQ9tAJQhd-4Zs1h1fAP-3VzZshr1GFqxRDnI2o2tbDLxdTdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Magento Debug Log
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected Magento debug.log file was publicly accessible. This file contained sensitive debugging information including full server paths, stack traces, customer activity, internal code paths, cache data, and cron job details.

## PoC

```yaml
id: magento-debug-log-exposure

info:
  name: Magento Debug Log - Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Magento debug.log file was publicly accessible. This file contained sensitive debugging information including full server paths, stack traces, customer activity, internal code paths, cache data, and cron job details.
  reference:
    - https://devdocs.magento.com/guides/v2.4/config-guide/log/log-intro.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-538
  metadata:
    max-request: 1
    verified: true
  tags: magento,exposure,logs,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/var/log/debug.log"

    max-size: 500000

    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "main.DEBUG", "main.CRITICAL", "main.ERROR", "main.INFO")'
          - 'contains_any(body, "Magento\\", "/vendor/magento/", "cache_invalidate", "Cron Job")'
          - 'contains_any(content_type, "text/x-log")'
          - 'status_code == 200'
        condition: and
# digest: 490a0046304402202267ea31f445cc68783804f8d861e4f6b8d1c5758705186b3987ce36165ac73a0220186cf35cff52357e91874eb4352826f7555e84518651078b235df3db57783880:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_magento-debug-log-exposure-magento-debug-log-exposure.yaml`](../../pocs/2026/2026_magento-debug-log-exposure-magento-debug-log-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/magento-debug-log-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/magento-debug-log-exposure_28625
- https://s4e.io/tools/magento-debug-log-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20838097206
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-15
