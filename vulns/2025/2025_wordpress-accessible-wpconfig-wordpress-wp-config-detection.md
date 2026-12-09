---
title: 'wordpress-accessible-wpconfig: WordPress wp-config Detection'
cve: ''
severity: 高危
type: ''
vendor: wordpress
product: wordpress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-accessible-wpconfig.yaml
biupoc_url: https://poc.biu.life/ti/G4s-Fd6s9d9er4ECA430IJXUnJ1hdD594r8lN2sm1T25IxJT3YaC266vFl-q2XQJMUtaPH3eKzBqAtjz6DtS-WpIeUy46Ub9EddE
references:
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/wordpress-accessible-wpconfig.yaml
- https://github.com/projectdiscovery/nuclei/issues/299
- https://github.com/projectdiscovery/nuclei-templates
---

# wordpress-accessible-wpconfig: WordPress wp-config Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G4s-Fd6s9d9er4ECA430IJXUnJ1hdD594r8lN2sm1T25IxJT3YaC266vFl-q2XQJMUtaPH3eKzBqAtjz6DtS-WpIeUy46Ub9EddE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wordpress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

WordPress `wp-config` was discovered. This file is remotely accessible and its content available for reading.

## PoC

```yaml
id: wordpress-accessible-wpconfig

info:
  name: WordPress wp-config Detection
  author: Kiblyn11,zomsop82,madrobot,geeknik,daffainfo,r12w4n,tess,0xpugal,mastercho,c4sper0
  severity: high
  description: WordPress `wp-config` was discovered. This file is remotely accessible and its content available for reading.
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 32
  tags: wordpress,backup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/wp-config.php"
        - "/.wp-config.php.swp"
        - "/wp-config-sample.php"
        - "/wp-config.inc"
        - "/wp-config.old"
        - "/wp-config.txt"
        - "/wp-config.php.txt"
        - "/wp-config.php.bak"
        - "/wp-config.php.BAK"
        - "/wp-config.php.old"
        - "/wp-config.php.OLD"
        - "/wp-config.php.dist"
        - "/wp-config.php.inc"
        - "/wp-config.php.swp"
        - "/wp-config.php.html"
        - "/wp-config-backup.txt"
        - "/wp-config.php.save"
        - "/wp-config.php.SAVE"
        - "/wp-config.php~"
        - "/wp-config.php-backup"
        - "/wp-config.php.orig"
        - "/wp-config.php_orig"
        - "/wp-config.php.original"
        - "/wp-config.backup"
        - "/_wpeprivate/config.json"
        - "/config.php.zip"
        - "/config.php.tar.gz"
        - "/config.php.new"
        - "/common/config.php.new"
        - "/wp-config.php.bk"
        - "/home/{{DN}}WORDPRESS.txt"
        - "/home/{{DN}}-WORDPRESS.txt"

    stop-at-first-match: true

    matchers-condition: or
    matchers:
      - type: word
        words:
          - "DB_NAME"
          - "DB_PASSWORD"
        part: body
        condition: and

      - type: word
        part: body
        words:
          - "DBNAME"
          - "PASSWORD"
        condition: and

      - type: word
        part: body
        words:
          - "DB_USERNAME"
          - "DB_PASSWORD"
        condition: and
# digest: 4b0a00483046022100944eda6fabca2de8243af6f8f09b0f5cbeb9cf521e2b110770d83435d4da3fd8022100feb96452becdbd8dbc910db8a43fbf608e2056757118ea41ad9cce2692a4332a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wordpress-accessible-wpconfig-wordpress-wp-config-detection.yaml`](../../pocs/2025/2025_wordpress-accessible-wpconfig-wordpress-wp-config-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wordpress-accessible-wpconfig.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/wordpress-accessible-wpconfig.yaml
- https://github.com/projectdiscovery/nuclei/issues/299
- https://github.com/projectdiscovery/nuclei-templates
