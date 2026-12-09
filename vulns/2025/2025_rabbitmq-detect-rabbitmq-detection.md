---
title: 'rabbitmq-detect: RabbitMQ Detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: RabbitMQ
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/rabbitmq-detect.yaml
biupoc_url: https://poc.biu.life/ti/p8ETvyT2Dps8iBRnQbz0qM9UHVAvmtEy-aP0hLQHF7tLq8UPIZcs6XrLVjSXu12N2utuyQ
references:
- https://gist.github.com/simran-sankhala/5f7ab0ebe36c4b5853ab341d0cd920bb
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/rabbitmq-detect.yaml
---

# rabbitmq-detect: RabbitMQ Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p8ETvyT2Dps8iBRnQbz0qM9UHVAvmtEy-aP0hLQHF7tLq8UPIZcs6XrLVjSXu12N2utuyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：RabbitMQ
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

RabbitMQ is an open-source message-broker software that originally implemented the Advanced Message Queuing Protocol and has since been extended with a plug-in architecture to support Streaming Text Oriented Messaging Protocol, MQ Telemetry Transport, and other protocols.shodan: product:"RabbitMQ"

## PoC

```yaml
id: rabbitmq-detect

info:
  name: RabbitMQ Detection
  author: pussycat0x
  severity: info
  description: |-
    RabbitMQ is an open-source message-broker software that originally implemented the Advanced Message Queuing Protocol and has since been extended with a plug-in architecture to support Streaming Text Oriented Messaging Protocol, MQ Telemetry Transport, and other protocols.
    shodan: product:"RabbitMQ"
  reference:
    - https://nmap.org/nsedoc/scripts/amqp-info.html
  tags: network,rabbitmq,oss
  created: 2023/08/07

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "AMQP\u0000\u0000\t\u0001"
    expression: response.raw.bcontains(b'publisher_confirmst') && response.raw.bcontains(b'RabbitMQ')
  r1:
    request:
      type: tcp
      host: "{{host}}:5672"
      data: "AMQP\u0000\u0000\t\u0001"
    expression: response.raw.bcontains(b'publisher_confirmst') && response.raw.bcontains(b'RabbitMQ')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_rabbitmq-detect-rabbitmq-detection.yaml`](../../pocs/2025/2025_rabbitmq-detect-rabbitmq-detection.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/rabbitmq-detect.yaml
- https://gist.github.com/simran-sankhala/5f7ab0ebe36c4b5853ab341d0cd920bb
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/rabbitmq-detect.yaml
