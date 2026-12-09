---
title: 'apache-hive-config: Apache Hive Configuration - Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Hive Config
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-hive-config.yaml
biupoc_url: https://poc.biu.life/ti/Fecui2vKIYI5LSIWQnoY5BuQgl85XqEOXdvMpz525EYKv2fddLFKULXKpokBbkSgBMJ8JETDPey30HAIDNsBVYiAynt6p-i0
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://cve.imfht.com/poc_detail/4316c93fe93c29d4b46e3ea9e07c29603f154d15
- https://hive.apache.org/docs/latest/user/hive-configurations/
- https://hive.apache.org/docs/latest/admin/adminmanual-configuration/
- https://hive.apache.org/docs/latest/user/configuration-properties/
---

# apache-hive-config: Apache Hive Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fecui2vKIYI5LSIWQnoY5BuQgl85XqEOXdvMpz525EYKv2fddLFKULXKpokBbkSgBMJ8JETDPey30HAIDNsBVYiAynt6p-i0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Hive Config
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Detects if the config page of the Apache Hive is exposed.

## PoC

```yaml
id: apache-hive-config

info:
  name: Apache Hive Configuration - Exposure
  author: icarot
  severity: medium
  description: |
    Detects if the config page of the Apache Hive is exposed.
  reference:
    - 'https://github.com/apache/hive'
  classification:
    cpe: cpe:2.3:a:apache:hive:4.6.0:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: hive
    shodan-query: title:"HiveServer2"
  tags: apache,hive,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/conf"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'hive.conf.'
          - '<configuration>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100fd18fc42068949c8f5b6e829f5a7190012ef92a02556b4b1c00e749339a6381f022100f43826823edbb5548fce6bac8f49c3e69201ec672ef4a9446ab855ee8537174d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-hive-config-apache-hive-configuration-exposure.yaml`](../../pocs/2025/2025_apache-hive-config-apache-hive-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-hive-config.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://cve.imfht.com/poc_detail/4316c93fe93c29d4b46e3ea9e07c29603f154d15
- https://hive.apache.org/docs/latest/user/hive-configurations/
- https://hive.apache.org/docs/latest/admin/adminmanual-configuration/
- https://hive.apache.org/docs/latest/user/configuration-properties/
