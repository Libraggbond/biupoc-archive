---
title: 'yarn-manager-exposure: Apache YARN ResourceManager Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache YARN ResourceManager Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/yarn-manager-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-6yQ3N8MMS2qHu8905fO_9BmCjwWJXYg8kr6K2R2sJRlkIH0xyNR_FfSdH8o-KSWJvk58-Tcd3lCLtFQPxIK7L80Ydr2GDdoTLuQfAf7RA-sy1XIjg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/yarn-manager-exposure.yaml
---

# yarn-manager-exposure: Apache YARN ResourceManager Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-6yQ3N8MMS2qHu8905fO_9BmCjwWJXYg8kr6K2R2sJRlkIH0xyNR_FfSdH8o-KSWJvk58-Tcd3lCLtFQPxIK7L80Ydr2GDdoTLuQfAf7RA-sy1XIjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache YARN ResourceManager Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache YARN ResourceManager panel was detected.

## PoC

```yaml
id: yarn-manager-exposure

info:
  name: Apache YARN ResourceManager Panel - Detect
  author: pdteam
  severity: low
  description: Apache YARN ResourceManager panel was detected.
  classification:
    cpe: cpe:2.3:a:apache:hadoop:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: apache
    product: hadoop
  tags: panel,apache,yarn,exposure,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/cluster/cluster'

    matchers:
      - type: word
        words:
          - 'hadoop'
          - 'resourcemanager'
          - 'logged in as: dr.who'
        condition: and
# digest: 4b0a004830460221009a42af875c53fefe27c0b1808f297db55ea9b482c4fd5443a158e507a8796682022100fa13c9528c7256bc0b5d5511c262efd969d50ffc3db0a153a57441c5500d27b4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_yarn-manager-exposure-apache-yarn-resourcemanager-panel-detect.yaml`](../../pocs/2025/2025_yarn-manager-exposure-apache-yarn-resourcemanager-panel-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/yarn-manager-exposure.yaml
