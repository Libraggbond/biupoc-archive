---
title: 'wordfence-waf-logs-disclosure: WordPress Wordfence - WAF Logs and Data Disclosure'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: Wordfence WordPress
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wordfence-waf-logs-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/8GhkUDc18hk3UQpVwavnLm4rbSKTUOfU1AqkaPWcm6pD9p91Vps5msTnZQeRb8GQNQTS65BCN2V5nBQOd2aWUm5TC6So4YGTdIf6WzquxhOSA_SVzGkirJg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wordfence-waf-logs-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-wordfence-waf-logs-and-data-disclosure_28418
- https://s4e.io/tools/wordpress-wordfence-waf-logs-and-data-disclosure-detection-scanner
- https://www.wordfence.com/help/firewall/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20438303793
---

# wordfence-waf-logs-disclosure: WordPress Wordfence - WAF Logs and Data Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8GhkUDc18hk3UQpVwavnLm4rbSKTUOfU1AqkaPWcm6pD9p91Vps5msTnZQeRb8GQNQTS65BCN2V5nBQOd2aWUm5TC6So4YGTdIf6WzquxhOSA_SVzGkirJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Wordfence WordPress
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

The Wordfence Security plugin creates various log and data files in the wflogs directory. If directory listing is enabled or files are directly accessible, sensitive information about blocked attacks, IP addresses, and firewall configuration may be exposed.

## PoC

```yaml
id: wordfence-waf-logs-disclosure

info:
  name: WordPress Wordfence - WAF Logs and Data Disclosure
  author: ritikchaddha
  severity: low
  description: |
    The Wordfence Security plugin creates various log and data files in the wflogs directory. If directory listing is enabled or files are directly accessible, sensitive information about blocked attacks, IP addresses, and firewall configuration may be exposed.
  reference:
    - https://wordpress.org/support/topic/detect-suspicious-content-in-word-fence-wflogs-in-my-site/
    - https://wordpress.org/support/topic/syn_sent-in-wflogs-filename-php/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-538
  metadata:
    max-request: 3
    verified: true
    fofa-query: body="/plugins/wordfence"
  tags: wordpress,wp,wp-plugin,wordfence,logs,exposure,vuln

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true
    matchers:
      - type: word
        part: body
        words:
          - "plugins/wordfence"
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/wp-content/wflogs/"
      - "{{BaseURL}}/wp-content/plugins/wordfence/lib/wflogs/"
      - "{{BaseURL}}/wp-content/plugins/wordfence/tmp/"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Index of"

      - type: word
        part: body
        words:
          - "/wp-content/wflogs"
          - "/wp-content/plugins/wordfence"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a004730450220136b37cf5a3eaacca5d3a9b072da82d8f42fb134ef4085dc0ac66b5c119e26d9022100fafa14feec0b2d050a48943702f7d053dbb7187ce9f3e8bc16b27e10052c30be:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wordfence-waf-logs-disclosure-wordpress-wordfence-waf-logs-and-data-disclosure.yaml`](../../pocs/2026/2026_wordfence-waf-logs-disclosure-wordpress-wordfence-waf-logs-and-data-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wordfence-waf-logs-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-wordfence-waf-logs-and-data-disclosure_28418
- https://s4e.io/tools/wordpress-wordfence-waf-logs-and-data-disclosure-detection-scanner
- https://www.wordfence.com/help/firewall/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20438303793
