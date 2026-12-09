---
title: 'redis-unauthorized: Redis Unauthorized'
cve: ''
severity: 高危
type: ''
vendor: redis
product: Redis
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/redis-unauthorized.yaml
biupoc_url: https://poc.biu.life/ti/-P_MtIBRHteF2TaiePORvgvxqllTz8QJCPOGaT1TQsO50xfHS4ISr-2UOq2mOVZEytAE
references:
- https://www.acunetix.com/vulnerabilities/web/redis-unauthorized-access-vulnerability/
- https://oneuptime.com/blog/post/2026-03-31-redis-prevent-unauthorized-access-ssrf/view
- https://medium.com/@impratikdabhi/exploiting-the-unprotected-how-i-gained-unauthorized-access-to-redis-5070eea7da35
- https://github.com/mihneamanolache/redis-exploit
- https://medium.com/@Victor.Z.Zhu/redis-unauthorized-access-vulnerability-simulation-victor-zhu-ac7a71b2e419
- https://censys.com/blog/databases-exposed-redis/
- https://hackviser.com/tactics/pentesting/services/redis
- https://www.tenable.com/plugins/nessus/100634
- https://github.com/Ezploisite/Redis-Unauthorized-Access/blob/master/README.md
- https://thehackernews.com/2022/09/over-39000-unauthenticated-redis.html
---

# redis-unauthorized: Redis Unauthorized

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-P_MtIBRHteF2TaiePORvgvxqllTz8QJCPOGaT1TQsO50xfHS4ISr-2UOq2mOVZEytAE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Redis
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Redis因为配置不当，会导致未授权访问，在一定条件成立的情况下，Redis服务器以root身份运行，黑客就能够给root账户写入SSH公钥文件，然后直接通过SSH登录目标受害的服务器，就能够直接提权目标服务器，然后进行一系列的数据增删查改操作，甚至是泄露信息，勒索加密等等，会对日常业务造成恶劣的影响。fofa: app="redis"

## PoC

```yaml
id: redis-unauthorized

info:
  name: Redis Unauthorized
  author: zan8in
  severity: high
  verified: true
  description: |-
    Redis因为配置不当，会导致未授权访问，在一定条件成立的情况下，Redis服务器以root身份运行，黑客就能够给root账户写入SSH公钥文件，然后直接通过SSH登录目标受害的服务器，就能够直接提权目标服务器，然后进行一系列的数据增删查改操作，甚至是泄露信息，勒索加密等等，会对日常业务造成恶劣的影响。
    fofa: app="redis"
  reference:
    - https://developer.aliyun.com/article/515894
  tags: network,redis,unauth

set:
  hostname: request.url.host
  host: request.url.domain
rules:
  r0:
    request:
      type: tcp
      host: "{{hostname}}"
      data: "*1\r\n$4\r\ninfo\r\n"
    expression: response.raw.bcontains(b'redis_version') || response.raw.bcontains(b'72656469735f76657273696f6')
  r1:
    request:
      type: tcp
      host: "{{host}}:6379"
      data: "*1\r\n$4\r\ninfo\r\n"
    expression: response.raw.bcontains(b'redis_version') || response.raw.bcontains(b'72656469735f76657273696f6')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_redis-unauthorized-redis-unauthorized.yaml`](../../pocs/2025/2025_redis-unauthorized-redis-unauthorized.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/redis-unauthorized.yaml
- https://www.acunetix.com/vulnerabilities/web/redis-unauthorized-access-vulnerability/
- https://oneuptime.com/blog/post/2026-03-31-redis-prevent-unauthorized-access-ssrf/view
- https://medium.com/@impratikdabhi/exploiting-the-unprotected-how-i-gained-unauthorized-access-to-redis-5070eea7da35
- https://github.com/mihneamanolache/redis-exploit
- https://medium.com/@Victor.Z.Zhu/redis-unauthorized-access-vulnerability-simulation-victor-zhu-ac7a71b2e419
- https://censys.com/blog/databases-exposed-redis/
- https://hackviser.com/tactics/pentesting/services/redis
- https://www.tenable.com/plugins/nessus/100634
- https://github.com/Ezploisite/Redis-Unauthorized-Access/blob/master/README.md
- https://thehackernews.com/2022/09/over-39000-unauthenticated-redis.html
