---
title: 'orangescrum-install: Orangescrum Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: orangescrum
product: Orangescrum
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/orangescrum-install.yaml
biupoc_url: https://poc.biu.life/ti/5FcvRUXIoA-Vq2pQFYFqT-6Q56NLQQwQpmb6ZdjdODgFvFak3okYQSLfZFvY7IHoDQ6uL8-eKeI66P5lPe_h4g
references:
- https://www.scribd.com/document/750003702/nykaa
- https://blog.orangescrum.com/complete-installation-guide-orangescrum/
- https://www.orangescrum.com/help/help-center/orangescrum-onpremises/installation-methods
- https://www.rosehosting.com/blog/orangescrum-on-ubuntu/
- https://www.slideshare.net/slideshow/a-complete-installation-guide-for-orangescrum/124028089
- https://medium.com/@jay.d/orangescrum-installation-simplified-4a7c2fc32e0f
- https://blog.orangescrum.com/orangescrum-installation-through-wizard/
- https://www.howtoforge.com/tutorial/ubuntu-orangescrum-installation/
- https://ericmathison.com/blog/how-to-install-orangescrum-with-docker
- https://blog.orangescrum.com/category/orangescrum-installation/
---

# orangescrum-install: Orangescrum Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5FcvRUXIoA-Vq2pQFYFqT-6Q56NLQQwQpmb6ZdjdODgFvFak3okYQSLfZFvY7IHoDQ6uL8-eKeI66P5lPe_h4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Orangescrum
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Orangescrum is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: orangescrum-install

info:
  name: Orangescrum Exposed Installation
  author: ritikchaddha
  severity: high
  description: Orangescrum is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:orangescrum:orangescrum:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: orangescrum
    product: orangescrum
    shodan-query: title:"Orangescrum Setup Wizard"
  tags: misconfig,orangescrum,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Orangescrum Setup Wizard'

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009d1be4909a09d07a172d7c05ec65f31d148f0207a5bf92bb22d00c21601ccf5802203fbe2855718048698db8ca71dc6b9a608832f36427a8bc46a5b9bf83a4fb6b98:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_orangescrum-install-orangescrum-exposed-installation.yaml`](../../pocs/2025/2025_orangescrum-install-orangescrum-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/orangescrum-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://blog.orangescrum.com/complete-installation-guide-orangescrum/
- https://www.orangescrum.com/help/help-center/orangescrum-onpremises/installation-methods
- https://www.rosehosting.com/blog/orangescrum-on-ubuntu/
- https://www.slideshare.net/slideshow/a-complete-installation-guide-for-orangescrum/124028089
- https://medium.com/@jay.d/orangescrum-installation-simplified-4a7c2fc32e0f
- https://blog.orangescrum.com/orangescrum-installation-through-wizard/
- https://www.howtoforge.com/tutorial/ubuntu-orangescrum-installation/
- https://ericmathison.com/blog/how-to-install-orangescrum-with-docker
- https://blog.orangescrum.com/category/orangescrum-installation/
