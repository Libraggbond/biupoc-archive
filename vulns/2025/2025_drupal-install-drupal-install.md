---
title: 'drupal-install: Drupal Install'
cve: ''
severity: 高危
type: ''
vendor: drupal
product: drupal install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/drupal-install.yaml
biupoc_url: https://poc.biu.life/ti/XCTU3HD6K3wHnMEM8ozlClB5HdnB5lH-sql6uwPNnPBSgZ91B5Vo9CXv10NA5w
references:
- https://www.drupal.org/docs/getting-started/installing-drupal
- https://www.drupal.org/docs/develop/using-composer/manage-dependencies
- https://drupalize.me/tutorial/install-drupal-locally-ddev
- https://www.drupal.org/docs/getting-started/installing-drupal/drupal-quick-start-command
- https://new.drupal.org/download
- https://www.drupal.org/docs/getting-started/installing-drupal/install-drupal-using-ddev-for-local-development
- https://www.drupal.org/docs/develop/local-server-setup/windows-development-environment/installing-drupal-on-windows-for-local-usage
---

# drupal-install: Drupal Install

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XCTU3HD6K3wHnMEM8ozlClB5HdnB5lH-sql6uwPNnPBSgZ91B5Vo9CXv10NA5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：drupal install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Drupal Install panel exposed.

## PoC

```yaml
id: drupal-install

info:
  name: Drupal Install
  author: NkxxkN
  severity: high
  description: Drupal Install panel exposed.
  metadata:
    max-request: 2
    shodan-query:
      - http.component:"drupal"
      - cpe:"cpe:2.3:a:drupal:drupal"
    product: drupal
    vendor: drupal
  tags: misconfig,drupal,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php?profile=default"
      - "{{BaseURL}}/core/install.php"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 1
    matchers:
      - type: word
        words:
          - "<title>Choose language | Drupal</title>"
# digest: 4a0a00473045022100889c6dfc64e7e47e42139a9d50076d32999c5c989f3df786add9a6683c479cd102203dd93171bd33530cc57d2be0c4303fce55d2f4a1640873a5a983472d53085836:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_drupal-install-drupal-install.yaml`](../../pocs/2025/2025_drupal-install-drupal-install.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/drupal-install.yaml
- https://www.drupal.org/docs/getting-started/installing-drupal
- https://www.drupal.org/docs/develop/using-composer/manage-dependencies
- https://drupalize.me/tutorial/install-drupal-locally-ddev
- https://www.drupal.org/docs/getting-started/installing-drupal/drupal-quick-start-command
- https://new.drupal.org/download
- https://www.drupal.org/docs/getting-started/installing-drupal/install-drupal-using-ddev-for-local-development
- https://www.drupal.org/docs/develop/local-server-setup/windows-development-environment/installing-drupal-on-windows-for-local-usage
