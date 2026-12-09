---
title: 'php-fpm-status: PHP-FPM Status'
cve: ''
severity: ''
type: ''
vendor: php
product: php-fpm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/php-fpm-status.yaml
biupoc_url: https://poc.biu.life/ti/40xosn2T7Q3w67PPbnM2XrGQfAupixY_n8Ba-t2129QwbSJl4LnG5bWmI0Pnz-VFAx0
references:
- https://www.php.net/manual/en/fpm.status.php
- https://statuslist.app/uptime-monitoring/guides/php-fpm-status-page/
- https://gist.github.com/Jiab77/a9428050ab9bb3f17c5e33343da94fd8
- https://easyengine.io/tutorials/php/fpm-status-page/
- https://maxchadwick.xyz/blog/getting-the-php-fpm-status-from-the-command-line
- https://serverfault.com/questions/716996/php-fpm-status-page-is-not-displayed
- https://www.tecmint.com/enable-monitor-php-fpm-status-in-nginx/
- https://talk.plesk.com/threads/how-can-i-activate-php-fpm-status-page.353352/
- https://docs.dynatrace.com/docs/ingest-from/technology-support/application-software/php/php-fpm
---

# php-fpm-status: PHP-FPM Status

> 数据来源：[BiuPoC](https://poc.biu.life/ti/40xosn2T7Q3w67PPbnM2XrGQfAupixY_n8Ba-t2129QwbSJl4LnG5bWmI0Pnz-VFAx0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：php-fpm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: php-fpm-status

info:
  name: PHP-FPM Status
  author: geeknik
  severity: unknown
  metadata:
    max-request: 1
  tags: config,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/status?full"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'pool:'
          - 'process manager:'
          - 'start time:'
          - 'pid:'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f8a57c4b0e6f086b73d5fd57bf589befc57fc6e688a7b7fe804efec949aa52bc02206e8604fb9a2cbbc27e36c3981a8da56a1d158d618a1f3d3e6244516c5b3ff23d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_php-fpm-status-php-fpm-status.yaml`](../../pocs/2025/2025_php-fpm-status-php-fpm-status.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/php-fpm-status.yaml
- https://www.php.net/manual/en/fpm.status.php
- https://statuslist.app/uptime-monitoring/guides/php-fpm-status-page/
- https://gist.github.com/Jiab77/a9428050ab9bb3f17c5e33343da94fd8
- https://easyengine.io/tutorials/php/fpm-status-page/
- https://maxchadwick.xyz/blog/getting-the-php-fpm-status-from-the-command-line
- https://serverfault.com/questions/716996/php-fpm-status-page-is-not-displayed
- https://www.tecmint.com/enable-monitor-php-fpm-status-in-nginx/
- https://talk.plesk.com/threads/how-can-i-activate-php-fpm-status-page.353352/
- https://docs.dynatrace.com/docs/ingest-from/technology-support/application-software/php/php-fpm
