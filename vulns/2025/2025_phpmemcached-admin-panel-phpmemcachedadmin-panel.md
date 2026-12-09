---
title: 'phpmemcached-admin-panel: phpMemcachedAdmin Panel'
cve: ''
severity: 中危
type: ''
vendor: ''
product: phpmemcached admin panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmemcached-admin-panel.yaml
biupoc_url: https://poc.biu.life/ti/JyYpgpunKNSWixOabHOn7LS2chgXgKAiF0-7ye6IJLi7Oj-GGxgZqZ3i_yy1BL6j-1JThoDCaqcyN81U1xg
references:
- https://github.com/elijaa/phpmemcachedadmin
- https://github.com/hgschmie/phpmemcacheadmin
- https://code.google.com/archive/p/phpmemcacheadmin
- https://www.endpointdev.com/blog/2014/02/phpmemcachedadmin-graphicalweb/
- https://github.com/RobiNN1/phpCacheAdmin
- https://github.com/hatamiarash7/Memcached-Admin
- https://www.elijaa.org/phpmemcachedadmin-installation-guide.html
- https://phpcacheadmin.com/
---

# phpmemcached-admin-panel: phpMemcachedAdmin Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JyYpgpunKNSWixOabHOn7LS2chgXgKAiF0-7ye6IJLi7Oj-GGxgZqZ3i_yy1BL6j-1JThoDCaqcyN81U1xg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：phpmemcached admin panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

phpMemcachedAdmin Panel is exposed.

## PoC

```yaml
id: phpmemcached-admin-panel

info:
  name: phpMemcachedAdmin Panel
  author: tess
  severity: medium
  description: phpMemcachedAdmin Panel is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"phpMemcachedAdmin"
  tags: phpmemcached,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "phpMemcachedAdmin"
          - "Execute Commands on Servers"
        condition: and
        case-insensitive: true

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - "MemcachedAdmin ([0-9.]+)"
# digest: 490a00463044022058f01102f519fae1e075269292a340dbee676a81b93e185a0e2cf43988c415f202201b0569b31660ab3ebaf66f6ac2d20254519534fc366271b455e9900a492a8f86:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpmemcached-admin-panel-phpmemcachedadmin-panel.yaml`](../../pocs/2025/2025_phpmemcached-admin-panel-phpmemcachedadmin-panel.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmemcached-admin-panel.yaml
- https://github.com/elijaa/phpmemcachedadmin
- https://github.com/hgschmie/phpmemcacheadmin
- https://code.google.com/archive/p/phpmemcacheadmin
- https://www.endpointdev.com/blog/2014/02/phpmemcachedadmin-graphicalweb/
- https://github.com/RobiNN1/phpCacheAdmin
- https://github.com/hatamiarash7/Memcached-Admin
- https://www.elijaa.org/phpmemcachedadmin-installation-guide.html
- https://phpcacheadmin.com/
