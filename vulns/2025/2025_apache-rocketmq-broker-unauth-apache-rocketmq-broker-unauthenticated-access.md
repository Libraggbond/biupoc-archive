---
title: 'apache-rocketmq-broker-unauth: Apache Rocketmq Broker - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache Rocketmq Broker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/apache-rocketmq-broker-unauth.yaml
biupoc_url: https://poc.biu.life/ti/yQb-Jfg0ZsYHIKtVh5qGP-xkYRJyULyp0hJzLFUVwFCkBAcoFYxw0r5o2s6WPxIX7EOBuctGYFmy2ZmLeBzQGpO-3Lcto9vwXpoAZbsHCNw07WjbTWkZ
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/7675
- https://github.com/projectdiscovery/nuclei-templates/issues/7790
- https://nvd.nist.gov/vuln/detail/CVE-2023-33246
- https://blogs.juniper.net/en-us/threat-research/cve-2023-33246-apache-rocketmq-remote-code-execution-vulnerability
- https://rocketmq.apache.org/docs/security/01security/
- https://vulncheck.com/blog/rocketmq-exploit-payloads
- https://www.rapid7.com/db/vulnerabilities/apache-rocketmq-cve-2023-33246/
- https://www.vicarius.io/vsociety/posts/rocketmq-rce-cve-2023-33246-33247
- https://pentest-tools.com/vulnerabilities-exploits/apache-rocketmq-remote-code-execution_26
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/apache-rocketmq-broker-unauth.yaml
---

# apache-rocketmq-broker-unauth: Apache Rocketmq Broker - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yQb-Jfg0ZsYHIKtVh5qGP-xkYRJyULyp0hJzLFUVwFCkBAcoFYxw0r5o2s6WPxIX7EOBuctGYFmy2ZmLeBzQGpO-3Lcto9vwXpoAZbsHCNw07WjbTWkZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache Rocketmq Broker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Rocketmq Unauthenticated Access were detected.

## PoC

```yaml
id: apache-rocketmq-broker-unauth

info:
  name: Apache Rocketmq Broker - Unauthenticated Access
  author: j4vaovo
  severity: high
  description: |
    Apache Rocketmq Unauthenticated Access were detected.
  reference:
    - https://rocketmq.apache.org/docs/bestPractice/03access
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"RocketMQ"
    fofa-query: protocol="rocketmq"
  tags: network,rocketmq,broker,apache,unauth,misconfig,tcp,vuln
tcp:
  - inputs:
      - data: "000000820000007e7b22636f6465223a3130352c22666c6167223a302c226c616e6775616765223a224a415641222c226f7061717565223a312c2273657269616c697a655479706543757272656e74525043223a224a534f4e222c2276657273696f6e223a3434312c226578744669656c6473223a7b22746f706963223a2254455354227d7d"
        type: hex

    host:
      - "{{Hostname}}"
    port: 10911
    read-size: 2048

    matchers-condition: and
    matchers:
      - type: word
        words:
          - serializeTypeCurrentRPC
          - JAVA
          - opaque
          - version
        condition: and

      - type: word
        words:
          - "HTTP"
          - "FTP"
          - "html"
        negative: true
# digest: 4b0a00483046022100b19a647da88632d81d2a76601b8b88d4638037caee69f096212cbd7fd3a0ced0022100b1ab2536ee2a8db4c5ed2755eff5fa9c9f04abe5043785a252817546abe2f671:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-rocketmq-broker-unauth-apache-rocketmq-broker-unauthenticated-access.yaml`](../../pocs/2025/2025_apache-rocketmq-broker-unauth-apache-rocketmq-broker-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/issues/7675
- https://github.com/projectdiscovery/nuclei-templates/issues/7790
- https://nvd.nist.gov/vuln/detail/CVE-2023-33246
- https://blogs.juniper.net/en-us/threat-research/cve-2023-33246-apache-rocketmq-remote-code-execution-vulnerability
- https://rocketmq.apache.org/docs/security/01security/
- https://vulncheck.com/blog/rocketmq-exploit-payloads
- https://www.rapid7.com/db/vulnerabilities/apache-rocketmq-cve-2023-33246/
- https://www.vicarius.io/vsociety/posts/rocketmq-rce-cve-2023-33246-33247
- https://pentest-tools.com/vulnerabilities-exploits/apache-rocketmq-remote-code-execution_26
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/apache-rocketmq-broker-unauth.yaml
