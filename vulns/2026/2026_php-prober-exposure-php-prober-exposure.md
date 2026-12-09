---
title: 'php-prober-exposure: PHP Prober - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: PHP Prober
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/php-prober-exposure.yaml
biupoc_url: https://poc.biu.life/ti/gApqumm-BB93bUsQ6Qgl6pIyBEx95i56QjYLyk6aCd4qa-2XpKcY2Fqgj-bIAkzhJu9YFf6v1eE2
references:
- https://pentest-tools.com/vulnerabilities-exploits/php-prober-exposure_28695
- https://www.acunetix.com/vulnerabilities/web/php-x-prober-publicly-accessible/
- https://www.invicti.com/web-application-vulnerabilities/php-x-prober-publicly-accessible
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/92ad5e2ece0e6b23b5cf1a4833c22b98a1bba8ac
---

# php-prober-exposure: PHP Prober - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gApqumm-BB93bUsQ6Qgl6pIyBEx95i56QjYLyk6aCd4qa-2XpKcY2Fqgj-bIAkzhJu9YFf6v1eE2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：PHP Prober
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

PHP Prober Server exposure was detected.

## PoC

```yaml
id: php-prober-exposure

info:
  name: PHP Prober - Exposure
  author: ritikchaddha
  severity: medium
  description: PHP Prober Server exposure was detected.
  metadata:
    max-request: 1
    verified: true
    shodan-query: http.component:"php"
  tags: exposure,php,prober,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/prober.php"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Server Parameters'
          - 'PHP Prober'
          - 'Real-time Data'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022026dd338b80b11f179f488563268acb2616b088eda5f6a074f5d37df1229ecf53022031068216cd2ef571008c4d50c93af296dd2915513ca94874b40d71b1db0adb51:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_php-prober-exposure-php-prober-exposure.yaml`](../../pocs/2026/2026_php-prober-exposure-php-prober-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/php-prober-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/php-prober-exposure_28695
- https://www.acunetix.com/vulnerabilities/web/php-x-prober-publicly-accessible/
- https://www.invicti.com/web-application-vulnerabilities/php-x-prober-publicly-accessible
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/92ad5e2ece0e6b23b5cf1a4833c22b98a1bba8ac
