---
title: 'lantronix-xport-unauth: Lantronix XPort 6.10.0.1 - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Lantronix XPort
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/lantronix-xport-unauth.yaml
biupoc_url: https://poc.biu.life/ti/vhz8XSdRkkB9_3ix0sDa7IpGUmUkNdMf0MtAV6J62WjZOkIG6gr6ejCgFgVk7yEOzpizGEgjZ4X0B8xPr7w5I3hYYdoROdWpFY_u4kCoPdPARlT44IE
references:
- https://s4e.io/tools/lantronix-xport-unauthenticated-access-scanner
- https://www.runzero.com/blog/lantronix/
- https://zeropath.com/blog/cve-2025-2567-lantronix-xport-authentication-flaw
- https://www.securityweek.com/lantronix-device-used-in-critical-infrastructure-exposes-systems-to-remote-hacking/
- https://www.cisa.gov/news-events/ics-advisories/icsa-25-105-05
- https://www.channele2e.com/brief/lantronix-xport-vulnerability-puts-critical-infrastructure-at-risk
- https://www.scworld.com/brief/global-critical-infrastructure-threatened-by-lantronix-xport-flaw
- https://ltrxdev.atlassian.net/wiki/spaces/LTRXTS/pages/3130916865/CVE-2025-2567+Lantronix+XPort+Missing+Authentication+for+Critical+Function+vulnerability
- https://dariusfreamon.wordpress.com/2015/05/04/lantronix-xdirect-serial-to-ethernet-server-xport-unauthenticated-access/
- https://ts.lantronix.com/ftp/XPort-03/6.10.0.1/
---

# lantronix-xport-unauth: Lantronix XPort 6.10.0.1 - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vhz8XSdRkkB9_3ix0sDa7IpGUmUkNdMf0MtAV6J62WjZOkIG6gr6ejCgFgVk7yEOzpizGEgjZ4X0B8xPr7w5I3hYYdoROdWpFY_u4kCoPdPARlT44IE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Lantronix XPort
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Lantronix XPort's telnet service is not configured to require authentication by default.An unauthenticated user can remotely administer the device by hitting 'Enter' when prompted by the telnet service.

## PoC

```yaml
id: lantronix-xport-unauth

info:
  name: Lantronix XPort 6.10.0.1 - Unauthenticated Access
  author: John Osborn (Summit Security Group,LLC)
  severity: high
  description: |
    The Lantronix XPort's telnet service is not configured to require authentication by default.An unauthenticated user can remotely administer the device by hitting 'Enter' when prompted by the telnet service.
  reference:
    - https://www.lantronix.com/wp-content/uploads/pdf/XPort_UG.pdf
  metadata:
    verified: true
  tags: misconfig,tcp,default-login,network,vuln

tcp:
  - inputs:
      - data: "\r\n"
      - read: 2048

    host:
      - "{{Hostname}}"
    port: 9999

    matchers:
      - type: word
        words:
          - "Security"
          - "Expert"
          - "Channel"
          - "ARP cache"
        condition: and
# digest: 490a0046304402206a696b06dfed2d9e90a9ea5b217ecdf617f319a717d32fbc0a1501b55561ff8402205d46ee5c5ac9ea4b2b78559bd3aa0dec2c79e6ba4d26264c2bd92eb1584d032a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lantronix-xport-unauth-lantronix-xport-6-10-0-1-unauthenticated-access.yaml`](../../pocs/2025/2025_lantronix-xport-unauth-lantronix-xport-6-10-0-1-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/lantronix-xport-unauth.yaml
- https://s4e.io/tools/lantronix-xport-unauthenticated-access-scanner
- https://www.runzero.com/blog/lantronix/
- https://zeropath.com/blog/cve-2025-2567-lantronix-xport-authentication-flaw
- https://www.securityweek.com/lantronix-device-used-in-critical-infrastructure-exposes-systems-to-remote-hacking/
- https://www.cisa.gov/news-events/ics-advisories/icsa-25-105-05
- https://www.channele2e.com/brief/lantronix-xport-vulnerability-puts-critical-infrastructure-at-risk
- https://www.scworld.com/brief/global-critical-infrastructure-threatened-by-lantronix-xport-flaw
- https://ltrxdev.atlassian.net/wiki/spaces/LTRXTS/pages/3130916865/CVE-2025-2567+Lantronix+XPort+Missing+Authentication+for+Critical+Function+vulnerability
- https://dariusfreamon.wordpress.com/2015/05/04/lantronix-xdirect-serial-to-ethernet-server-xport-unauthenticated-access/
- https://ts.lantronix.com/ftp/XPort-03/6.10.0.1/
