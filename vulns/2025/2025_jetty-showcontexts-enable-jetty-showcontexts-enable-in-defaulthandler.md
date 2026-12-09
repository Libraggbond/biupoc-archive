---
title: 'jetty-showcontexts-enable: Jetty showContexts Enable in DefaultHandler'
cve: ''
severity: 低危
type: ''
vendor: eclipse
product: Jetty
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jetty-showcontexts-enable.yaml
biupoc_url: https://poc.biu.life/ti/3KtuAkkLqAGJMESB6Jk2KVo0SrALYnPHoD8mVhHaA600GQt80AeQiEy87sbgDc_bopXWmJI_AvpwICTtosEIWx7VFUWClEYnuklepIznJwXp
references:
- https://s4e.io/tools/jetty-showcontext-enable-in-defaulthandler-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jetty-showcontexts-enable.yaml
- https://stackoverflow.com/questions/4202275/how-to-prevent-jetty-from-showing-context-related-information
- https://javadoc.jetty.org/jetty-12/org/eclipse/jetty/server/handler/DefaultHandler.html
- https://jetty.org/docs/jetty/12.1/operations-guide/modules/standard.html
- https://github.com/eclipse/jetty.project/issues/197
---

# jetty-showcontexts-enable: Jetty showContexts Enable in DefaultHandler

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3KtuAkkLqAGJMESB6Jk2KVo0SrALYnPHoD8mVhHaA600GQt80AeQiEy87sbgDc_bopXWmJI_AvpwICTtosEIWx7VFUWClEYnuklepIznJwXp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Jetty
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jetty showContexts is Enabled in DefaultHandler

## PoC

```yaml
id: jetty-showcontexts-enable

info:
  name: Jetty showContexts Enable in DefaultHandler
  author: dhiyaneshDK
  severity: low
  description: Jetty showContexts is Enabled in DefaultHandler
  reference:
    - https://github.com/jaeles-project/jaeles-signatures/blob/master/common/jetty-showcontexts-enable.yaml
    - https://swarm.ptsecurity.com/jetty-features-for-hacking-web-apps/
  classification:
    cpe: cpe:2.3:a:eclipse:jetty:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: eclipse
    product: jetty
    shodan-query: html:"contexts known to this"
  tags: jetty,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Contexts known to this server are:"

      - type: status
        status:
          - 404
# digest: 4b0a00483046022100dbca3a870764649edd8e61a3a9096e8248187a4f9128cf9fbee3e37c90e42c30022100d8a845f22e47e41afbc22421efe1ba0aae6b7bbd3891d2c3ddc8b84e474cb244:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jetty-showcontexts-enable-jetty-showcontexts-enable-in-defaulthandler.yaml`](../../pocs/2025/2025_jetty-showcontexts-enable-jetty-showcontexts-enable-in-defaulthandler.yaml)


## 参考链接

- https://s4e.io/tools/jetty-showcontext-enable-in-defaulthandler-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jetty-showcontexts-enable.yaml
- https://stackoverflow.com/questions/4202275/how-to-prevent-jetty-from-showing-context-related-information
- https://javadoc.jetty.org/jetty-12/org/eclipse/jetty/server/handler/DefaultHandler.html
- https://jetty.org/docs/jetty/12.1/operations-guide/modules/standard.html
- https://github.com/eclipse/jetty.project/issues/197
