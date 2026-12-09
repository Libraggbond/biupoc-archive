---
title: 'drupal7-elfinder-rce: Drupal 7 Elfinder - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: drupal
product: Drupal 7 Elfinder
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/drupal/drupal7-elfinder-rce.yaml
biupoc_url: https://poc.biu.life/ti/-nK8n_ZVjkjaA3KSBJUXwqfOt8dDJt6jIsmZcsT7fZQ6IAeBtlU2SK7R4FAdHg8YwdL-R2RIE5-YJADcuUrMHQMEzJpO3sv92vazzdht
references:
- https://pentest-tools.com/vulnerabilities-exploits/drupal-7-elfinder-remote-code-execution_26927
- https://docs.escape.tech/documentation/reference/vulnerabilities/drupal7_elfinder_rce/
- https://github.com/Kro0oz/drupal-7-elfinder
- https://github.com/0xr2r/drupal-elfinder
- https://github.com/projectdiscovery/nuclei-templates/issues/8865
- https://www.exploit-db.com/exploits/51864
---

# drupal7-elfinder-rce: Drupal 7 Elfinder - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-nK8n_ZVjkjaA3KSBJUXwqfOt8dDJt6jIsmZcsT7fZQ6IAeBtlU2SK7R4FAdHg8YwdL-R2RIE5-YJADcuUrMHQMEzJpO3sv92vazzdht) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Drupal 7 Elfinder
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies Drupal sites with the elfinder library installed, which could be vulnerable to unrestricted file upload through the connector.php file.When this component is detected, the site may be vulnerable to remote code execution attacks via PHP file uploads.This template only detects the presence of the vulnerable component and does not perform any exploitation.

## PoC

```yaml
id: drupal7-elfinder-rce

info:
  name: Drupal 7 Elfinder - Remote Code Execution
  author: 1337kro
  severity: critical
  description: |
    Identifies Drupal sites with the elfinder library installed, which could be vulnerable to unrestricted file upload through the connector.php file.When this component is detected, the site may be vulnerable to remote code execution attacks via PHP file uploads.This template only detects the presence of the vulnerable component and does not perform any exploitation.
  reference:
    - https://github.com/Kro0oz/drupal-7-elfinder
  remediation: |
    Remove the elfinder library if not needed, or implement proper file upload restrictions and input validation. Additionally, consider implementing Web Application Firewall rules to block access to the connector.php file.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
    cvss-score: 9.8
    cwe-id: CWE-434
  metadata:
    verified: true
    fofa-query: app="drupal"
    product: Drupal
    vendor: Drupal
  tags: drupal,elfinder,filemanager,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sites/all/libraries/elfinder/connectors/php/connector.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '{"cwd":'

      - type: word
        part: content_type
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d0788225f302d9ea33a67ae8d552784dfd1510474f274bf20abaaf74914f93b1022100efca50658114af29c68e367a15777af80e7647961e4b9c71443276dfc8b7a93b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_drupal7-elfinder-rce-drupal-7-elfinder-remote-code-execution.yaml`](../../pocs/2025/2025_drupal7-elfinder-rce-drupal-7-elfinder-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/drupal/drupal7-elfinder-rce.yaml
- https://pentest-tools.com/vulnerabilities-exploits/drupal-7-elfinder-remote-code-execution_26927
- https://docs.escape.tech/documentation/reference/vulnerabilities/drupal7_elfinder_rce/
- https://github.com/Kro0oz/drupal-7-elfinder
- https://github.com/0xr2r/drupal-elfinder
- https://github.com/projectdiscovery/nuclei-templates/issues/8865
- https://www.exploit-db.com/exploits/51864
