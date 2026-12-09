---
title: 'exposed-zookeeper: Apache ZooKeeper - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache ZooKeeper
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-zookeeper.yaml
biupoc_url: https://poc.biu.life/ti/utwk6rzUYggV4WbsH8SdMARTsBD65xVx7vgQrAZ_fbjE6Kf_JA3Awsb-dno0S7t_DgLU2l9CMHod44VRAD7m5tbcUrYRDH8guh09vEX7HkYb
references:
- https://www.acunetix.com/vulnerabilities/web/apache-zookeeper-unauthorized-access-vulnerability/
- https://hackerone.com/reports/154369
- https://zookeeper.apache.org/security.html
- https://github.com/projectdiscovery/nuclei-templates/issues/11076
- https://www.rapid7.com/db/modules/auxiliary/gather/zookeeper_info_disclosure/
- https://github.com/projectdiscovery/nuclei-templates/issues/11074
- https://github.com/microsoft/pai/issues/2965
- https://www.miggo.io/vulnerability-database/cve/CVE-2019-0201
- https://www.resolvedsecurity.com/vulnerability-catalog/CVE-2019-0201
- https://blog.zerowl.io/apache-zookeeper-vulnerability-allow-attackers-to-access-sensitive-data
---

# exposed-zookeeper: Apache ZooKeeper - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/utwk6rzUYggV4WbsH8SdMARTsBD65xVx7vgQrAZ_fbjE6Kf_JA3Awsb-dno0S7t_DgLU2l9CMHod44VRAD7m5tbcUrYRDH8guh09vEX7HkYb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache ZooKeeper
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache ZooKeeper was able to be accessed without any required authentication.

## PoC

```yaml
id: exposed-zookeeper

info:
  name: Apache ZooKeeper - Unauthenticated Access
  author: pdteam
  severity: high
  description: Apache ZooKeeper was able to be accessed without any required authentication.
  reference:
    - https://zookeeper.apache.org/security.html
  metadata:
    max-request: 1
  tags: network,zookeeper,unauth,exposure,tcp,discovery

tcp:
  - inputs:
      - data: "envi\r\nquit\r\n"

    host:
      - "{{Hostname}}"
    port: 2181
    read-size: 2048

    matchers:
      - type: word
        words:
          - "zookeeper.version"
# digest: 4a0a004730450221009c44b5f530cfc18cbf470145be3ccd938c24546154a445810c7765f8877107630220673bdcd121e86cc1797ecf4146a71979452bba610e48c0760fe5b73dee78c406:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-zookeeper-apache-zookeeper-unauthenticated-access.yaml`](../../pocs/2025/2025_exposed-zookeeper-apache-zookeeper-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/exposed-zookeeper.yaml
- https://www.acunetix.com/vulnerabilities/web/apache-zookeeper-unauthorized-access-vulnerability/
- https://hackerone.com/reports/154369
- https://zookeeper.apache.org/security.html
- https://github.com/projectdiscovery/nuclei-templates/issues/11076
- https://www.rapid7.com/db/modules/auxiliary/gather/zookeeper_info_disclosure/
- https://github.com/projectdiscovery/nuclei-templates/issues/11074
- https://github.com/microsoft/pai/issues/2965
- https://www.miggo.io/vulnerability-database/cve/CVE-2019-0201
- https://www.resolvedsecurity.com/vulnerability-catalog/CVE-2019-0201
- https://blog.zerowl.io/apache-zookeeper-vulnerability-allow-attackers-to-access-sensitive-data
