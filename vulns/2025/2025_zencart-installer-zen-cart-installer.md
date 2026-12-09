---
title: 'zencart-installer: Zen Cart Installer'
cve: ''
severity: 高危
type: ''
vendor: zen-cart
product: Zen Cart Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zencart-installer.yaml
biupoc_url: https://poc.biu.life/ti/x-YlmDhLiYnP0NEJVCthpEDQmadDaY_0MqyMaAN_M_cguucyBujk1TQF0oYriwrPU7jPUIM
references:
- https://github.com/zencart/zencart
- https://docs.zen-cart.com/user/first_steps/how_do_i_install/
- https://docs.zen-cart.com/user/first_steps/get_zen_cart/
- https://www.zen-cart.com/content.php/19-download
- https://sourceforge.net/projects/zencart/
- https://docs.zen-cart.com/user/installing/
- https://github.com/zencart/zencart/releases
- https://www.zen-cart.com/
---

# zencart-installer: Zen Cart Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x-YlmDhLiYnP0NEJVCthpEDQmadDaY_0MqyMaAN_M_cguucyBujk1TQF0oYriwrPU7jPUIM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Zen Cart Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zen Cart is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: zencart-installer

info:
  name: Zen Cart Installer
  author: DhiyaneshDk
  severity: high
  description: Zen Cart is susceptible to the Installation page exposure due to misconfiguration.
  reference:
    - https://www.zen-cart.com/
  classification:
    cpe: cpe:2.3:a:zen-cart:zen_cart:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: zen-cart
    product: zen_cart
    shodan-query: html:"shopping cart program by zen cart"
    fofa-query: title="Installer" && icon_hash="899320116"
  tags: misconfig,zencart,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/zc_install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Zen Cart&reg; Installer</title>'

      - type: status
        status:
          - 200
# digest: 490a004630440220066be9361dd6282b8216e7c372d9d54cef0e8a75cc93718b1f57841a7cb3baea02205b3ea92efdc141e3e5edc4c44297b8cf15cf5d5c75aa7b954bcb555c6b672eb0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zencart-installer-zen-cart-installer.yaml`](../../pocs/2025/2025_zencart-installer-zen-cart-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/zencart-installer.yaml
- https://github.com/zencart/zencart
- https://docs.zen-cart.com/user/first_steps/how_do_i_install/
- https://docs.zen-cart.com/user/first_steps/get_zen_cart/
- https://www.zen-cart.com/content.php/19-download
- https://sourceforge.net/projects/zencart/
- https://docs.zen-cart.com/user/installing/
- https://github.com/zencart/zencart/releases
- https://www.zen-cart.com/
