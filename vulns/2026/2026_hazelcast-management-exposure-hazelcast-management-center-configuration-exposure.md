---
title: 'hazelcast-management-exposure: Hazelcast Management Center - Configuration Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Hazelcast Management Center
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hazelcast-management-exposure.yaml
biupoc_url: https://poc.biu.life/ti/2opJLfLtE_7nx3F3M2GVTXwT-lrBqn64vDZnmEDDBfh_xwDfB1SpDR_I18cni4pwZ5pwxxl1bxb9kk8_b1JkfT01I0GjFubvnlqPbBQRkYDLLeO873Dh
references: []
---

# hazelcast-management-exposure: Hazelcast Management Center - Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2opJLfLtE_7nx3F3M2GVTXwT-lrBqn64vDZnmEDDBfh_xwDfB1SpDR_I18cni4pwZ5pwxxl1bxb9kk8_b1JkfT01I0GjFubvnlqPbBQRkYDLLeO873Dh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Hazelcast Management Center
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Detected poor architectural configurations or unsecured REST API endpoints in Hazelcast by checking the cluster endpoint, which exposes internal member IPs, UUIDs, and version information.

## PoC

```yaml
id: hazelcast-management-exposure

info:
  name: Hazelcast Management Center - Configuration Exposure
  author: S3R4PH
  severity: medium
  description: |
    Detected poor architectural configurations or unsecured REST API endpoints in Hazelcast by checking the cluster endpoint, which exposes internal member IPs, UUIDs, and version information.
  remediation: |
    Disable the Hazelcast REST API if not required. If its use is necessary, restrict network exposure, enable authentication mechanisms, limit access through firewall rules, and allow only trusted hosts to access the service.
  reference:
    - https://docs.hazelcast.com/imdg/latest/management-center/rest-api
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-306
  metadata:
    verified: true
    shodan-query: html:"hazelcast"
  tags: config,exposure,hazelcast

http:
  - method: GET
    path:
      - "{{BaseURL}}/hazelcast/rest/cluster"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "memberVersion"
          - "members"
        condition: and

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: cluster-uuids
        part: body
        group: 1
        regex:
          - '"uuid":"([^"]+)"'
# digest: 490a004630440220328a830b556b256953890bbc98825af3616fbfba1a7c244c341c39717d4b9e9d022025e7f11a4de00b58f7756f51078ac9b666cdd44723770851f05125a55c5e5bb8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_hazelcast-management-exposure-hazelcast-management-center-configuration-exposure.yaml`](../../pocs/2026/2026_hazelcast-management-exposure-hazelcast-management-center-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hazelcast-management-exposure.yaml
- 无
