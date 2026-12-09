---
title: 'erlang-daemon: Erlang Port Mapper Daemon'
cve: ''
severity: 低危
type: ''
vendor: ''
product: erlang-daemon
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/erlang-daemon.yaml
biupoc_url: https://poc.biu.life/ti/C26yQoB7NP-tWvq9v4hoNXpN-kIEpMqaUmq_yOCzgNLcS5AT1Ut2r8YlTbr6syjmH7OaGlQCnfwF
references:
- https://www.erlang.org/docs/26/man/epmd
- https://github.com/erlang/epmd
- https://www.shadowserver.org/what-we-do/network-reporting/accessible-erlang-port-mapper-report-daemon/
- https://www.rabbitmq.com/blog/2024/12/18/epmd-public-exposure
- https://www.rapid7.com/db/modules/exploit/multi/misc/erlang_cookie_rce/
- https://angelica.gitbook.io/hacktricks/network-services-pentesting/4369-pentesting-erlang-port-mapper-daemon-epmd
- https://www.exploit-db.com/exploits/46024
- https://nmap.org/nsedoc/scripts/epmd-info.html
- https://www.erlang.org/doc/apps/erts/erl_dist_protocol.html
- https://manpages.ubuntu.com/manpages/focal/man1/epmd.1.html
---

# erlang-daemon: Erlang Port Mapper Daemon

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C26yQoB7NP-tWvq9v4hoNXpN-kIEpMqaUmq_yOCzgNLcS5AT1Ut2r8YlTbr6syjmH7OaGlQCnfwF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：erlang-daemon
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The erlang port mapper daemon is used to coordinate distributed erlang instances. His job is to keep track of which node name listens on which address. Hence, epmd map symbolic node names to machine addresses.

## PoC

```yaml
id: erlang-daemon

info:
  name: Erlang Port Mapper Daemon
  author: pussycat0x,daffainfo
  severity: low
  description: |
    The erlang port mapper daemon is used to coordinate distributed erlang instances. His job is to keep track of which node name listens on which address. Hence, epmd map symbolic node names to machine addresses.
  reference:
    - https://nmap.org/nsedoc/scripts/epmd-info.html
    - https://book.hacktricks.xyz/network-services-pentesting/4369-pentesting-erlang-port-mapper-daemon-epmd
    - https://medium.com/@_sadshade/couchdb-erlang-and-cookies-rce-on-default-settings-b1e9173a4bcd
  metadata:
    verified: true
    max-request: 1
    shodan-query: product:"Erlang Port Mapper Daemon"
  tags: demon,enum,erlang,epmd,network,misconfig,tcp,discovery
tcp:
  - inputs:
      - data: "\x00\x01\x6e"

    host:
      - "{{Hostname}}"
    port: 4369

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "HTTP/1.1"
        negative: true

      - type: word
        words:
          - "name"
          - "at port"
        condition: and

    extractors:
      - type: regex
        regex:
          - 'name (.*?) at port ([0-9]+)'
# digest: 4a0a004730450220652e6da89820c2400f5dd4b3f058f1cb6efff32ddfe094c286141a84dbca9165022100ee106914bd0d6419329454e96b93e2b7405026c4ec523720fda918c8e28e5879:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_erlang-daemon-erlang-port-mapper-daemon.yaml`](../../pocs/2025/2025_erlang-daemon-erlang-port-mapper-daemon.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/erlang-daemon.yaml
- https://www.erlang.org/docs/26/man/epmd
- https://github.com/erlang/epmd
- https://www.shadowserver.org/what-we-do/network-reporting/accessible-erlang-port-mapper-report-daemon/
- https://www.rabbitmq.com/blog/2024/12/18/epmd-public-exposure
- https://www.rapid7.com/db/modules/exploit/multi/misc/erlang_cookie_rce/
- https://angelica.gitbook.io/hacktricks/network-services-pentesting/4369-pentesting-erlang-port-mapper-daemon-epmd
- https://www.exploit-db.com/exploits/46024
- https://nmap.org/nsedoc/scripts/epmd-info.html
- https://www.erlang.org/doc/apps/erts/erl_dist_protocol.html
- https://manpages.ubuntu.com/manpages/focal/man1/epmd.1.html
