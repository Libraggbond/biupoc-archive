---
title: 'webuzo-installer: Webuzo Installer'
cve: ''
severity: 高危
type: ''
vendor: softaculous
product: Webuzo Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webuzo-installer.yaml
biupoc_url: https://poc.biu.life/ti/jqYgXl0ctEcfyNxUzbcutUt6GRw8b0UbHx8X90ChoiQDbepQw3-X-vdpW3TpLLJV
references:
- https://webuzo.com/docs/installing-webuzo/install
- https://webuzo.com/docs/installing-webuzo
- https://webuzo.com/
- https://www.webuzo.com/downloads/
- https://www.softaculous.com/for-webuzo/
- https://www.virtualizor.com/blog/how-to-install-webuzo-on-ubuntu/
- https://kb.hosting.com/docs/installing-webuzo
- https://github.com/clientexec/webuzo-server
- https://github.com/valerianpereira/webuzo-docker-centos
- https://docs.vultr.com/how-to-install-webuzo-v3-on-ubuntu-20-04-lts
---

# webuzo-installer: Webuzo Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jqYgXl0ctEcfyNxUzbcutUt6GRw8b0UbHx8X90ChoiQDbepQw3-X-vdpW3TpLLJV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Webuzo Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Webuzo is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: webuzo-installer

info:
  name: Webuzo Installer
  author: DhiyaneshDk
  severity: high
  description: Webuzo is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:softaculous:webuzo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: softaculous
    product: webuzo
    shodan-query: title:"Webuzo Installer"
  tags: misconfig,webuzo,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Webuzo Installer'
          - 'Webuzo Initial Setup'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008ed534639aeccb9efc1650a38514510e75e585365247d3992804cfdb8a9cf85e022100ed9a96438b43f31387f1f231a841655bad12a682f08bb4b194a27694e0b5d622:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_webuzo-installer-webuzo-installer.yaml`](../../pocs/2025/2025_webuzo-installer-webuzo-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/webuzo-installer.yaml
- https://webuzo.com/docs/installing-webuzo/install
- https://webuzo.com/docs/installing-webuzo
- https://webuzo.com/
- https://www.webuzo.com/downloads/
- https://www.softaculous.com/for-webuzo/
- https://www.virtualizor.com/blog/how-to-install-webuzo-on-ubuntu/
- https://kb.hosting.com/docs/installing-webuzo
- https://github.com/clientexec/webuzo-server
- https://github.com/valerianpereira/webuzo-docker-centos
- https://docs.vultr.com/how-to-install-webuzo-v3-on-ubuntu-20-04-lts
