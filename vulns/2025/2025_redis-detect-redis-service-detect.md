---
title: 'redis-detect: Redis Service - Detect'
cve: ''
severity: 低危
type: ''
vendor: redis
product: Redis Detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/redis-detect.yaml
biupoc_url: https://poc.biu.life/ti/6K2JjaYhY7YZoIY9RLtXfqmr8hH89OTG--s9GcqWtlj21tRyxC99VwZoyM6K-Hnx-XtcghZ_
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/redis-detect.yaml
- https://www.tenable.com/plugins/nessus/100635
- https://hackviser.com/tactics/pentesting/services/redis
- https://github.com/projectdiscovery/nuclei-templates/commits?after=f9ffc906959e60b978e7d63d2d326830de4c5786+34
- https://forum.greenbone.net/t/function-null-called-from-gb-redis-detect-nasl-severe-bug-unhandled-transport-layer-1/12839
---

# redis-detect: Redis Service - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6K2JjaYhY7YZoIY9RLtXfqmr8hH89OTG--s9GcqWtlj21tRyxC99VwZoyM6K-Hnx-XtcghZ_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Redis Detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redis service was detected.

## PoC

```yaml
id: redis-detect

info:
  name: Redis Service - Detect
  author: pussycat0x
  severity: info
  verified: true
  description: |-
    Redis service was detected.
  tags: network,redis
  created: 2023/08/07

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "*1\r\n$4\r\ninfo\r\n"
    expression: response.raw.bcontains(b'DENIED Redis') || response.raw.bcontains(b'CONFIG REWRITE') || response.raw.bcontains(b'NOAUTH Authentication') || response.raw.bcontains(b'72656469735f76657273696f6')
  r1:
    request:
      type: tcp
      host: "{{host}}:6379"
      data: "*1\r\n$4\r\ninfo\r\n"
    expression: response.raw.bcontains(b'DENIED Redis') || response.raw.bcontains(b'CONFIG REWRITE') || response.raw.bcontains(b'NOAUTH Authentication') || response.raw.bcontains(b'72656469735f76657273696f6')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_redis-detect-redis-service-detect.yaml`](../../pocs/2025/2025_redis-detect-redis-service-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/redis-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/redis-detect.yaml
- https://www.tenable.com/plugins/nessus/100635
- https://hackviser.com/tactics/pentesting/services/redis
- https://github.com/projectdiscovery/nuclei-templates/commits?after=f9ffc906959e60b978e7d63d2d326830de4c5786+34
- https://forum.greenbone.net/t/function-null-called-from-gb-redis-detect-nasl-severe-bug-unhandled-transport-layer-1/12839
