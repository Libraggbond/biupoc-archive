---
title: 'memcached-stats: Memcached stats disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: memcached
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/memcached-stats.yaml
biupoc_url: https://poc.biu.life/ti/yqzYVayEAWop8cwlIh_OQQop_efbu5eU9ZlHdAvTdg02-x5zPrImL8aoVWEyFVy2adJJ8OPTMMow
references:
- https://projectdiscovery.io/blog/writing-network-templates-with-nuclei
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/memcached-stats.yaml
- https://hackviser.com/tactics/pentesting/services/memcached
- https://systemweakness.com/hunting-on-memcached-servers-dumping-data-3d0a3ba9f2b5
- https://exchange.xforce.ibmcloud.com/vulnerabilities/50444
- https://cystack.net/vulnscan/d.memcached_stats
- https://www.rapid7.com/db/modules/auxiliary/scanner/memcached/memcached_amp/
- https://docs.memcached.org/protocols/basic/
- https://medium.com/@riyanyan2/unsecured-memcached-server-leading-to-sensitive-information-disclosure-dfa2bd2dfdb4
- https://www.invicti.com/web-application-vulnerabilities/memcached-unauthorized-access-vulnerability
---

# memcached-stats: Memcached stats disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yqzYVayEAWop8cwlIh_OQQop_efbu5eU9ZlHdAvTdg02-x5zPrImL8aoVWEyFVy2adJJ8OPTMMow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：memcached
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Memcached stats is used to return server statistics such as PID, version, connections, etc.

## PoC

```yaml
id: memcached-stats

info:
  name: Memcached stats disclosure
  author: pdteam
  severity: low
  description: |
    Memcached stats is used to return server statistics such as PID, version, connections, etc.
  metadata:
    max-request: 1
  tags: network,memcached,misconfig,tcp,vuln

tcp:
  - inputs:
      - data: "stats\r\n\r\nquit\r\n"

    host:
      - "{{Hostname}}"
    port: 11211
    read-size: 2048

    matchers:
      - type: word
        words:
          - "STAT "
# digest: 490a00463044022062c4d64b03be5a4ea177f6aecbc031c3b22f47ef7d4dfedd05b95042df3b964c022072581f0df86a9b80679ec8e7bc9b6b971922f60e7594a3f4635a090f395a95e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_memcached-stats-memcached-stats-disclosure.yaml`](../../pocs/2025/2025_memcached-stats-memcached-stats-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/memcached-stats.yaml
- https://projectdiscovery.io/blog/writing-network-templates-with-nuclei
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/memcached-stats.yaml
- https://hackviser.com/tactics/pentesting/services/memcached
- https://systemweakness.com/hunting-on-memcached-servers-dumping-data-3d0a3ba9f2b5
- https://exchange.xforce.ibmcloud.com/vulnerabilities/50444
- https://cystack.net/vulnscan/d.memcached_stats
- https://www.rapid7.com/db/modules/auxiliary/scanner/memcached/memcached_amp/
- https://docs.memcached.org/protocols/basic/
- https://medium.com/@riyanyan2/unsecured-memcached-server-leading-to-sensitive-information-disclosure-dfa2bd2dfdb4
- https://www.invicti.com/web-application-vulnerabilities/memcached-unauthorized-access-vulnerability
