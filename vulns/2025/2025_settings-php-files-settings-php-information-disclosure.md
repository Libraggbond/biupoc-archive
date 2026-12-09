---
title: 'settings-php-files: settings.php - Information Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: settings php files
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/settings-php-files.yaml
biupoc_url: https://poc.biu.life/ti/mHUPZMsx5mbAKYlgiDkKCPULK4ULPqA-AWnFSSc7OtB5EmwDzk-Adr4WFKP-LlQYJan27cb4LwZMzJKgsD9FzyXtV_teBfyrA8s
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/generic-php-files.yaml
- https://www.drupal.org/project/samlauth/issues/3284901
- https://docs.escape.tech/documentation/platform/vulnerabilities/exposed_settings_php/
- https://docs.pantheon.io/guides/php/settings-php
- https://www.drupal.org/project/drupal/issues/3525129
- https://sourcery.ai/vulnerabilities/php-lang-security-phpinfo-use
- https://perishablepress.com/htaccess-secure-phpinfo-php/
- https://medium.com/@cybersecplayground/part-1-3-understanding-phpinfo-the-accidental-goldmine-c662da63a3c7
- https://security.alwaysdata.com/task/140
- https://www.tenable.com/plugins/nessus/46803
---

# settings-php-files: settings.php - Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mHUPZMsx5mbAKYlgiDkKCPULK4ULPqA-AWnFSSc7OtB5EmwDzk-Adr4WFKP-LlQYJan27cb4LwZMzJKgsD9FzyXtV_teBfyrA8s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：settings php files
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

settings.php source code was detected via backup files.

## PoC

```yaml
id: settings-php-files

info:
  name: settings.php - Information Disclosure
  author: sheikhrishad
  severity: medium
  description: settings.php source code was detected via backup files.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 7
  tags: exposure,backup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/settings.php.bak"
      - "{{BaseURL}}/settings.php.dist"
      - "{{BaseURL}}/settings.php.old"
      - "{{BaseURL}}/settings.php.save"
      - "{{BaseURL}}/settings.php.swp"
      - "{{BaseURL}}/settings.php.txt"
      - "{{BaseURL}}/config/settings.old.php"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "DB_NAME"
          - "DB"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402201d6bc365d8e186803116f9f3baceb9cc06da8a3db4a63be40700fa4e45db179a0220467614f32a5490e9562ab9f45d668b5ef880552ff60783c10600048b46da2d31:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_settings-php-files-settings-php-information-disclosure.yaml`](../../pocs/2025/2025_settings-php-files-settings-php-information-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/settings-php-files.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/generic-php-files.yaml
- https://www.drupal.org/project/samlauth/issues/3284901
- https://docs.escape.tech/documentation/platform/vulnerabilities/exposed_settings_php/
- https://docs.pantheon.io/guides/php/settings-php
- https://www.drupal.org/project/drupal/issues/3525129
- https://sourcery.ai/vulnerabilities/php-lang-security-phpinfo-use
- https://perishablepress.com/htaccess-secure-phpinfo-php/
- https://medium.com/@cybersecplayground/part-1-3-understanding-phpinfo-the-accidental-goldmine-c662da63a3c7
- https://security.alwaysdata.com/task/140
- https://www.tenable.com/plugins/nessus/46803
