---
title: 'wpmudev-pub-keys: Wpmudev Dashboard Pub Key'
cve: ''
severity: 中危
type: ''
vendor: ''
product: wpmudev-pub-keys
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wpmudev-pub-keys.yaml
biupoc_url: https://poc.biu.life/ti/mN5rW3NiyM-fe_Xa-wUp8CQtZRucXsYJ0KxBwLmFIXf8TKFlxxqi1jPv7F9KNTHryKOykSU059Zd774ikA_-
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/vulnerabilities/wordpress/wpmudev-pub-keys.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://wpmudev.com/docs/wpmu-dev-plugins/wpmu-dev-dashboard-plugin-instructions/
- https://wpmudev.com/docs/hub-2-0/your-wpmu-dev-account/
- https://wpmudev.com/project/wpmu-dev-dashboard/
- https://wpmudev.com/forums/topic/wpmu-dev-dashboard-ssh-public-keys/
- https://wpmudev.com/docs/hosting/sftp-ssh/
---

# wpmudev-pub-keys: Wpmudev Dashboard Pub Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mN5rW3NiyM-fe_Xa-wUp8CQtZRucXsYJ0KxBwLmFIXf8TKFlxxqi1jPv7F9KNTHryKOykSU059Zd774ikA_-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：wpmudev-pub-keys
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Wpmudev Wordpress Plugin public key leaked.

## PoC

```yaml
id: wpmudev-pub-keys

info:
  name: Wpmudev Dashboard Pub Key
  author: dhiyaneshDk
  severity: medium
  description: Wpmudev Wordpress Plugin public key leaked.
  reference:
    - https://www.exploit-db.com/ghdb/6443
  metadata:
    max-request: 1
  tags: wordpress,edb,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/wp-content/plugins/wpmudev-updates/keys/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /"
          - ".pub"
          - "wpmudev"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e543a9da77bb37dc37aa75bd2c5e38122575dc16f6a10f87533fc4aeecca30f102203a97a97c0ffa3383647452af5f6c2ef8eda229dec3fb4bfb51ca9292f0819271:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wpmudev-pub-keys-wpmudev-dashboard-pub-key.yaml`](../../pocs/2025/2025_wpmudev-pub-keys-wpmudev-dashboard-pub-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wpmudev-pub-keys.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/vulnerabilities/wordpress/wpmudev-pub-keys.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://wpmudev.com/docs/wpmu-dev-plugins/wpmu-dev-dashboard-plugin-instructions/
- https://wpmudev.com/docs/hub-2-0/your-wpmu-dev-account/
- https://wpmudev.com/project/wpmu-dev-dashboard/
- https://wpmudev.com/forums/topic/wpmu-dev-dashboard-ssh-public-keys/
- https://wpmudev.com/docs/hosting/sftp-ssh/
