---
title: 'webtrees-install: WebTrees Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: webtrees
product: WebTrees
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webtrees-install.yaml
biupoc_url: https://poc.biu.life/ti/zPuVh9Lqz-cEbeOcPaAGVrJK-VTmmbkFGYLNQU42yZyjP9-84DdwyUZPBnC1iXucqNXvvha-Vn18UIopMOs3ww
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webtrees-install.yaml
- https://webtrees.net/install/
- https://www.scribd.com/document/750003702/nykaa
- https://webtrees.net/
- https://github.com/fisharebest/webtrees/releases
- https://blog.genealogybytim.com/2020/07/17/webtrees-on-a-home-server-installing-the-webtrees-software/
- https://mariushosting.com/how-to-install-webtrees-on-your-synology-nas/
- https://github.com/nathanvaughn/webtrees-docker
- https://templeknights.download/2023/09/28/setting-up-webtrees-family-tree-server/
---

# webtrees-install: WebTrees Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zPuVh9Lqz-cEbeOcPaAGVrJK-VTmmbkFGYLNQU42yZyjP9-84DdwyUZPBnC1iXucqNXvvha-Vn18UIopMOs3ww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WebTrees
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

WebTrees is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: webtrees-install

info:
  name: WebTrees Exposed Installation
  author: ritikchaddha
  severity: high
  description: WebTrees is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:webtrees:webtrees:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: webtrees
    product: webtrees
    shodan-query: title:"Setup wizard for webtrees"
  tags: misconfig,webtrees,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Setup wizard for webtrees'

      - type: status
        status:
          - 200
# digest: 490a00463044022028396d42e9b5baccbda2612e6d4da91d323814de800d125d1e9ab559c1c4378f022017d3eab4d6949547fa9e07d067f1e0b2ff6bd02c015ae7fdbcc752b379fe749f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_webtrees-install-webtrees-exposed-installation.yaml`](../../pocs/2025/2025_webtrees-install-webtrees-exposed-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webtrees-install.yaml
- https://webtrees.net/install/
- https://www.scribd.com/document/750003702/nykaa
- https://webtrees.net/
- https://github.com/fisharebest/webtrees/releases
- https://blog.genealogybytim.com/2020/07/17/webtrees-on-a-home-server-installing-the-webtrees-software/
- https://mariushosting.com/how-to-install-webtrees-on-your-synology-nas/
- https://github.com/nathanvaughn/webtrees-docker
- https://templeknights.download/2023/09/28/setting-up-webtrees-family-tree-server/
