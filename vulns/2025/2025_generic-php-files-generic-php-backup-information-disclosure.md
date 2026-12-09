---
title: 'generic-php-files: Generic PHP Backup Information Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: generic-php-files
published: '2025-11-07'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/generic-php-files.yaml
biupoc_url: https://poc.biu.life/ti/QAapDEAv-fsD2Wn_YKotMxNXL7RfnctFSDymZTceZktkncBn4CC5iKyNuvSROxGPoAvS7z9B-dq1AfSSQnVQ5NMMeJ-dENxBZ-j8DnI8dFQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/generic-php-files.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.2
- https://cve.imfht.com/poc_detail/a40e29996692fcef9722a732803937fffd9921e6
- https://medium.com/@AhmadSopyan/information-disclosure-part-3-source-code-disclosure-via-backup-files-ce26138745c7
- https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-via-backup-files
---

# generic-php-files: Generic PHP Backup Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QAapDEAv-fsD2Wn_YKotMxNXL7RfnctFSDymZTceZktkncBn4CC5iKyNuvSROxGPoAvS7z9B-dq1AfSSQnVQ5NMMeJ-dENxBZ-j8DnI8dFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：generic-php-files
- **收录日期**：2025-11-07
- **PoC 状态**：Public

## 描述

Generic php file source code was detected via backup files.

## PoC

```yaml
id: generic-php-files

info:
  name: Generic PHP Backup Information Disclosure
  author: sheikhrishad,matejsmycka
  severity: medium
  description: Generic php file source code was detected via backup files.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 14
  tags: exposure,backup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/settings.php.bak"
      - "{{BaseURL}}/settings.php.dist"
      - "{{BaseURL}}/settings.php.old"
      - "{{BaseURL}}/settings.php.save"
      - "{{BaseURL}}/.settings.php.swp"
      - "{{BaseURL}}/settings.php.txt"
      - "{{BaseURL}}/config/settings.old.php"
      - "{{BaseURL}}/config.php.bak"
      - "{{BaseURL}}/config.php.dist"
      - "{{BaseURL}}/config.php.old"
      - "{{BaseURL}}/config.php.save"
      - "{{BaseURL}}/.config.php.swp"
      - "{{BaseURL}}/config.php.txt"
      - "{{BaseURL}}/config/settings.old.php"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '<\?php\b[\s\S]*?\?>'
        part: body

      - type: word
        words:
          - "DB_NAME"
          - "DB"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 490a004630440220152bb3e0a63017f23eff3dbac5f4e544ecf0803be5fbac106a1bfdecb6e7f4c10220656f362eea57c82d2d8d370501c09ccea5c498065728107611508a5bcf6b0458:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_generic-php-files-generic-php-backup-information-disclosure.yaml`](../../pocs/2025/2025_generic-php-files-generic-php-backup-information-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/backups/generic-php-files.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.2
- https://cve.imfht.com/poc_detail/a40e29996692fcef9722a732803937fffd9921e6
- https://medium.com/@AhmadSopyan/information-disclosure-part-3-source-code-disclosure-via-backup-files-ce26138745c7
- https://portswigger.net/web-security/information-disclosure/exploiting/lab-infoleak-via-backup-files
