---
title: 'activemq-version: ActiveMQ Version Detect'
cve: ''
severity: 低危
type: ''
vendor: apache
product: ActiveMQ
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/activemq-version.yaml
biupoc_url: https://poc.biu.life/ti/ZJyy3LrBllFma8D46tERJY3W2bxjGisN3s1JGoq-ITSNvcFZjM9GuwGDhxVBxVqWJf4u8iAa8H9i
references:
- https://activemq.apache.org/components/classic/documentation/activemq-classic-command-line-tools-reference
- https://stackoverflow.com/questions/28230348/how-to-know-the-activemq-version
- https://www.runzero.com/blog/apache-activemq/
- https://activemq.apache.org/
- https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/activemq-version-management.html
- https://endoflife.date/apache-activemq
- https://activemq.apache.org/download.html
- https://www.vicarius.io/vsociety/posts/cve-2023-46604-detect-unauth-rce-in-activemq
- https://www.cvedetails.com/version-list/45/19047/1/Apache-Activemq.html
- https://activemq.apache.org/components/classic/download/classic-06-02-05
---

# activemq-version: ActiveMQ Version Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZJyy3LrBllFma8D46tERJY3W2bxjGisN3s1JGoq-ITSNvcFZjM9GuwGDhxVBxVqWJf4u8iAa8H9i) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ActiveMQ
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ActiveMQ Version Detect

## PoC

```yaml
id: activemq-version

info:
  name: ActiveMQ Version Detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    ActiveMQ Version Detect
  tags: activemq,version
  created: 2023/06/17

set:
  hostname: request.url.host
  host: request.url.domain
  port: request.url.port
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "\n"
      read-size: 1024
    expression: response.raw.ibcontains(b'ActiveMQ')
    extractors:
      - type: regex
        extractor:
          ext1: '"ProviderVersion.+(?P<version>[0-9]\\.[0-9]{1,2}\\.[0-9]{1,2})".bsubmatch(response.raw)'
          version: ext1["version"]
  r1:
    request:
      type: tcp
      host: "{{host}}:61616"
      data: "\n"
      read-size: 1024
    expression: response.raw.ibcontains(b'ActiveMQ')
    extractors:
      - type: regex
        extractor:
          ext1: '"ProviderVersion.+(?P<version>[0-9]\\.[0-9]{1,2}\\.[0-9]{1,2})".bsubmatch(response.raw)'
          version: ext1["version"]
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_activemq-version-activemq-version-detect.yaml`](../../pocs/2025/2025_activemq-version-activemq-version-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/activemq-version.yaml
- https://activemq.apache.org/components/classic/documentation/activemq-classic-command-line-tools-reference
- https://stackoverflow.com/questions/28230348/how-to-know-the-activemq-version
- https://www.runzero.com/blog/apache-activemq/
- https://activemq.apache.org/
- https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/activemq-version-management.html
- https://endoflife.date/apache-activemq
- https://activemq.apache.org/download.html
- https://www.vicarius.io/vsociety/posts/cve-2023-46604-detect-unauth-rce-in-activemq
- https://www.cvedetails.com/version-list/45/19047/1/Apache-Activemq.html
- https://activemq.apache.org/components/classic/download/classic-06-02-05
