---
title: 'apache-config: Apache Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: apache
product: apache-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-config.yaml
biupoc_url: https://poc.biu.life/ti/mbyTuioSWgZOvOsaYytUubNHMIXVMIj_IEdJXijsUhtX_d6pZaIYDYqwOnHv1xZGlN6lzkfZbtX8QGlPzc1A0f0g
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://serverfault.com/questions/232145/command-for-checking-apache-configuration
- https://httpd.apache.org/docs/2.4/configuring.html
---

# apache-config: Apache Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mbyTuioSWgZOvOsaYytUubNHMIXVMIj_IEdJXijsUhtX_d6pZaIYDYqwOnHv1xZGlN6lzkfZbtX8QGlPzc1A0f0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：apache-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache configuration file was detected.

## PoC

```yaml
id: apache-config

info:
  name: Apache Configuration File - Detect
  author: sheikhrishad
  severity: medium
  description: Apache configuration file was detected.
  remediation: Remove the configuration file from the web root.
  reference:
    - https://httpd.apache.org/docs/2.4/configuring.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,apache,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/apache.conf"

    matchers:
      - type: dsl
        dsl:
          - "contains(body, '<Directory') && contains(body, '</Directory>') && status_code == 200"
          - "contains(body, '<VirtualHost') && contains(body, '</VirtualHost>') && status_code == 200"
        condition: or
# digest: 4a0a0047304502204f30bbe0416c7bd0a3ade832a39a914ecec53a46f9a9d3ab52f5e0298ac4adcb022100c376674a69dfad9bed032b41ba3e0c6cd6468ceda922c31024fc6917921dccf0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-config-apache-configuration-file-detect.yaml`](../../pocs/2025/2025_apache-config-apache-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-config.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://serverfault.com/questions/232145/command-for-checking-apache-configuration
- https://httpd.apache.org/docs/2.4/configuring.html
