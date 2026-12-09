---
title: 'sonicwall-sslvpn-panel: SonicWall Virtual Office SSLVPN Panel'
cve: ''
severity: 低危
type: ''
vendor: sonicwall
product: SonicWall Virtual Office SSLVPN Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sonicwall-sslvpn-panel.yaml
biupoc_url: https://poc.biu.life/ti/04eTZaoH3vorM8HdbXBu666QX9HyhQ7TwnIa3Aklj0TFriPaqL64HiqrKJ2wJwdiUApO_9j7fZJKLtOeBr63ATO0E6DbngGL452aeLJENA
references:
- https://www.sonicwall.com/support/technical-documentation/docs/sonicos-7-0-0-0-ssl_vpn/Content/ssl-vpn-cofiguring-virt-office.htm
- https://www.sonicwall.com/support/technical-documentation/docs/sonicos-7-0-0-0-ssl_vpn/Content/ssl-vpn-configuring-web-portal.htm
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/sonicwall-sslvpn-panel.yaml
- https://bishopfox.com/blog/sonicwall-cve-2024-53704-ssl-vpn-session-hijacking
- https://www.sonicwall.com/support/knowledge-base/how-can-i-setup-ssl-vpn/kA1VN0000000HnJ0AU
- https://www.sonicwall.com/products/remote-access/vpn-clients
- https://www.sonicguard.com/SSL-VPN.asp
- https://community.spiceworks.com/t/sonicwall-sslvpn-virtual-office-available-over-the-web/260317
- https://www.sonicwall.com/support/video-tutorials/setup-ssl-vpn-on-a-sonicwall-firewall/5808681550001
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
---

# sonicwall-sslvpn-panel: SonicWall Virtual Office SSLVPN Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/04eTZaoH3vorM8HdbXBu666QX9HyhQ7TwnIa3Aklj0TFriPaqL64HiqrKJ2wJwdiUApO_9j7fZJKLtOeBr63ATO0E6DbngGL452aeLJENA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SonicWall Virtual Office SSLVPN Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

shodan: http.title:"Virtual Office"

## PoC

```yaml
id: sonicwall-sslvpn-panel

info:
  name: SonicWall Virtual Office SSLVPN Panel
  author: PR3R00T
  severity: info
  verified: true
  description: |-
    shodan: http.title:"Virtual Office"
  tags: sonicwall,sslvpn,panel
  created: 2023/07/01

rules:
  r0:
    request:
      method: GET
      path: /cgi-bin/welcome
    expression: response.status == 200 && response.body.bcontains(b'<title>Virtual Office</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_sonicwall-sslvpn-panel-sonicwall-virtual-office-sslvpn-panel.yaml`](../../pocs/2025/2025_sonicwall-sslvpn-panel-sonicwall-virtual-office-sslvpn-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/sonicwall-sslvpn-panel.yaml
- https://www.sonicwall.com/support/technical-documentation/docs/sonicos-7-0-0-0-ssl_vpn/Content/ssl-vpn-cofiguring-virt-office.htm
- https://www.sonicwall.com/support/technical-documentation/docs/sonicos-7-0-0-0-ssl_vpn/Content/ssl-vpn-configuring-web-portal.htm
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/sonicwall-sslvpn-panel.yaml
- https://bishopfox.com/blog/sonicwall-cve-2024-53704-ssl-vpn-session-hijacking
- https://www.sonicwall.com/support/knowledge-base/how-can-i-setup-ssl-vpn/kA1VN0000000HnJ0AU
- https://www.sonicwall.com/products/remote-access/vpn-clients
- https://www.sonicguard.com/SSL-VPN.asp
- https://community.spiceworks.com/t/sonicwall-sslvpn-virtual-office-available-over-the-web/260317
- https://www.sonicwall.com/support/video-tutorials/setup-ssl-vpn-on-a-sonicwall-firewall/5808681550001
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
