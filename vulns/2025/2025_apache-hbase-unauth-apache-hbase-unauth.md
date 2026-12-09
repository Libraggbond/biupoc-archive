---
title: 'apache-hbase-unauth: Apache Hbase Unauth'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Hbase
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-hbase-unauth.yaml
biupoc_url: https://poc.biu.life/ti/zwFeyV7_7HD2-sWDMMsHa2kSHsGErEC_4Rbj3k6ljqPVvXtIijJhESbUXFn_VMAFmNafnT604A
references:
- https://s4e.io/tools/apache-hbase-unauth-access-vulnerability-scanner
- https://www.cloudera.com/blog/technical/how-to-enable-user-authentication-and-authorization-in-apache-hbase.html
- https://issues.apache.org/jira/browse/HBASE-6314
- https://github.com/advisories/GHSA-535v-4x9q-446c
- https://mail-archives.apache.org/mod_mbox/hbase-user/201505.mbox/%3CCA+RK=_CFiTfQ2d0V+kuJx_y5izmYccaKjXaJ3V72KK7tbOhbkg@mail.gmail.com%3E
- https://docs.stackable.tech/home/24.3/hbase/usage-guide/security/
---

# apache-hbase-unauth: Apache Hbase Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zwFeyV7_7HD2-sWDMMsHa2kSHsGErEC_4Rbj3k6ljqPVvXtIijJhESbUXFn_VMAFmNafnT604A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Hbase
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Hbase is exposed.

## PoC

```yaml
id: apache-hbase-unauth

info:
  name: Apache Hbase Unauth
  author: pikpikcu
  severity: medium
  description: Apache Hbase is exposed.
  metadata:
    max-request: 1
  tags: apache,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/conf'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<name>hbase.defaults.for.version</name>'
          - '<source>hbase-default.xml</source>'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022023f126b498128cf543af24ed04a99e015438712debb3737479b1aa260cb32d7c0221009c18c7b352596eb6bb346e90ff4ce9f698bda2287b535f5bdfaf76b8b3aa8513:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-hbase-unauth-apache-hbase-unauth.yaml`](../../pocs/2025/2025_apache-hbase-unauth-apache-hbase-unauth.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-hbase-unauth.yaml
- https://s4e.io/tools/apache-hbase-unauth-access-vulnerability-scanner
- https://www.cloudera.com/blog/technical/how-to-enable-user-authentication-and-authorization-in-apache-hbase.html
- https://issues.apache.org/jira/browse/HBASE-6314
- https://github.com/advisories/GHSA-535v-4x9q-446c
- https://mail-archives.apache.org/mod_mbox/hbase-user/201505.mbox/%3CCA+RK=_CFiTfQ2d0V+kuJx_y5izmYccaKjXaJ3V72KK7tbOhbkg@mail.gmail.com%3E
- https://docs.stackable.tech/home/24.3/hbase/usage-guide/security/
