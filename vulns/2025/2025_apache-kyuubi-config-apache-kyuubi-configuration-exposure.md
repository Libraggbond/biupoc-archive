---
title: 'apache-kyuubi-config: Apache Kyuubi - Configuration Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Kyuubi
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-kyuubi-config.yaml
biupoc_url: https://poc.biu.life/ti/zVy1D96wqNskWfgyF6rBiIs52Qwee00dD9JFi968qfVC3jYYm4nm0Lp7-7h5VfEuks2zROcvfZYA_KeBip6UcSaAqRiCwEGujCo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-kyuubi-config.yaml
- https://cve.imfht.com/poc_detail/e6fed1dc399afc151146474af32d56c884896ea4
- https://securityonline.info/cve-2025-66518-high-severity-flaw-in-apache-kyuubi-exposes-local-server-files/
- https://kyuubi.apache.org/cve_list.html
- https://cvefeed.io/vuln/detail/CVE-2025-66518
- https://kyuubi.readthedocs.io/en/v1.8.0/configuration/settings.html
---

# apache-kyuubi-config: Apache Kyuubi - Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zVy1D96wqNskWfgyF6rBiIs52Qwee00dD9JFi968qfVC3jYYm4nm0Lp7-7h5VfEuks2zROcvfZYA_KeBip6UcSaAqRiCwEGujCo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Kyuubi
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects if path Appconfigs of Apache Kyuubi web application is exposed, getting internal information about the configuration made.

## PoC

```yaml
id: apache-kyuubi-config

info:
  name: Apache Kyuubi - Configuration Exposure
  author: icarot
  severity: medium
  description: |
    Detects if path Appconfigs of Apache Kyuubi web application is exposed, getting internal information about the configuration made.
  classification:
    cpe: cpe:2.3:a:apache:kyuubi:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: apache
    product: kyuubi
  tags: config,exposure,kyuubi,apache,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/engine-ui/0.0.0.0:4040/environment/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Environment</title>'
          - 'kyuubi'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204cabcb87d613bc0fa2b56de93f096ab8b5df10176d623ae5f1e60027718160f4022100eaca61b30204cfd63549052b5158cb0ad656b1acbf95a360d0aced694d683815:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-kyuubi-config-apache-kyuubi-configuration-exposure.yaml`](../../pocs/2025/2025_apache-kyuubi-config-apache-kyuubi-configuration-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-kyuubi-config.yaml
- https://cve.imfht.com/poc_detail/e6fed1dc399afc151146474af32d56c884896ea4
- https://securityonline.info/cve-2025-66518-high-severity-flaw-in-apache-kyuubi-exposes-local-server-files/
- https://kyuubi.apache.org/cve_list.html
- https://cvefeed.io/vuln/detail/CVE-2025-66518
- https://kyuubi.readthedocs.io/en/v1.8.0/configuration/settings.html
