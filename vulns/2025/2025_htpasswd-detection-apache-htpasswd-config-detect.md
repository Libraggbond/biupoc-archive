---
title: 'htpasswd-detection: Apache htpasswd Config - Detect'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache htpasswd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/htpasswd-detection.yaml
biupoc_url: https://poc.biu.life/ti/qnmWIdn0Pljmaga19pryTFDKg5UwCJaNENNwdWlkGSnntP7JRQiKPqngarkz7Gk5oPFHJSZRHhzo_jQ6tPF-onKlbA
references:
- https://github.com/geeknik/the-nuclei-templates/blob/main/htpasswd-detection.yaml
- https://pentest-tools.com/vulnerabilities-exploits/apache-htpasswd-config_25837
- https://projectdiscovery.io/blog/ultimate-nuclei-guide
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v7.3.0
- https://www.scribd.com/document/750003702/nykaa
---

# htpasswd-detection: Apache htpasswd Config - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qnmWIdn0Pljmaga19pryTFDKg5UwCJaNENNwdWlkGSnntP7JRQiKPqngarkz7Gk5oPFHJSZRHhzo_jQ6tPF-onKlbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache htpasswd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache htpasswd configuration was detected.

## PoC

```yaml
id: htpasswd-detection

info:
  name: Apache htpasswd Config - Detect
  author: geeknik
  severity: high
  description: Apache htpasswd configuration was detected.
  reference:
    - https://httpd.apache.org/docs/current/programs/htpasswd.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/.htpasswd"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - ":{SHA}"
          - ":$apr1$"
          - ":$2y$"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022047941c6ef98df6f25b3021cd44df09a96b6450add294338cc04d811a384b9d73022100bc8800981272b16bce05daf5acaeb558327bf2606379fa3188a7091c89e07b6c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_htpasswd-detection-apache-htpasswd-config-detect.yaml`](../../pocs/2025/2025_htpasswd-detection-apache-htpasswd-config-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/htpasswd-detection.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/htpasswd-detection.yaml
- https://pentest-tools.com/vulnerabilities-exploits/apache-htpasswd-config_25837
- https://projectdiscovery.io/blog/ultimate-nuclei-guide
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v7.3.0
- https://www.scribd.com/document/750003702/nykaa
