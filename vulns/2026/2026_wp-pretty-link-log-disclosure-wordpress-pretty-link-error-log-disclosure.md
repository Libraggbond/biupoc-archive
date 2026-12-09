---
title: 'wp-pretty-link-log-disclosure: WordPress Pretty Link - Error Log Disclosure'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: WordPress Pretty Link
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/wp-pretty-link-log-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/M3Gs0WU9a2HOPQ-QYmgD61aweOwWKuSV2C4A6nq7I93bEsfCDU16U0DxccDRENTO4JVPB5s9cvFyhQe8UeeIzsT-x1ugDCOERxrSIve9KokJQ633jqB_xQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/wp-pretty-link-log-disclosure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/34429149754ae807c4418570dfc28a66a9bfbdc6
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://wordpress.org/plugins/pretty-link/
- https://www.pluginvulnerabilities.com/2024/06/12/privilege-escalation-vulnerability-in-pretty-links/
---

# wp-pretty-link-log-disclosure: WordPress Pretty Link - Error Log Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M3Gs0WU9a2HOPQ-QYmgD61aweOwWKuSV2C4A6nq7I93bEsfCDU16U0DxccDRENTO4JVPB5s9cvFyhQe8UeeIzsT-x1ugDCOERxrSIve9KokJQ633jqB_xQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：WordPress Pretty Link
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected WordPress Pretty Link plugin debug log file, potentially revealing file paths, errors, and sensitive information.

## PoC

```yaml
id: wp-pretty-link-log-disclosure

info:
  name: WordPress Pretty Link - Error Log Disclosure
  author: 0x_Akoko
  severity: low
  description: |
    Detected WordPress Pretty Link plugin debug log file, potentially revealing file paths, errors, and sensitive information.
  reference:
    - https://wordpress.org/plugins/pretty-link/
  metadata:
    verified: true
    max-request: 1
  tags: wordpress,wp-plugin,exposure,pretty-link,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/plugins/pretty-link/error_log"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'regex("\\[\\d{2}-[A-Za-z]{3}-\\d{4} \\d{2}:\\d{2}:\\d{2}", body)'
          - 'contains_any(body, "PHP Fatal error:", "PHP Warning:", "PHP Notice:", "PHP Parse error:")'
        condition: and
# digest: 4a0a0047304502207fbc74eb6436217ced7bd3912fc7f3be0939963782700a187accef79d575a0e0022100801a2f649b8109464e291cd4cf8b8952d4bea61cb3d2f45d98ee96ee78091c63:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wp-pretty-link-log-disclosure-wordpress-pretty-link-error-log-disclosure.yaml`](../../pocs/2026/2026_wp-pretty-link-log-disclosure-wordpress-pretty-link-error-log-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/wp-pretty-link-log-disclosure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/34429149754ae807c4418570dfc28a66a9bfbdc6
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://wordpress.org/plugins/pretty-link/
- https://www.pluginvulnerabilities.com/2024/06/12/privilege-escalation-vulnerability-in-pretty-links/
