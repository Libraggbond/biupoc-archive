---
title: 'craftcms-debug-exposure: CraftCMS Debug Methods Exposed'
cve: ''
severity: 中危
type: ''
vendor: craftcms
product: CraftCMS
published: '2026-02-03'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/craftcms-debug-exposure.yaml
biupoc_url: https://poc.biu.life/ti/FvC6Hh-oHTo4ZBiXTbmqKt7kvjao7NQgvBca8gy9S2xE04FDw-bjVsTfbAvv7JmYixK1ZXqXxaSxOcAk85ZSrUTKG1utay6Y
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/craftcms-debug-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/craftcms-debug-methods-exposed_28744
- https://craftcms.com/knowledge-base/what-dev-mode-does
- https://www.acunetix.com/vulnerabilities/web/craft-cms-development-mode-enabled/
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-xgb7CW3N
- https://craftcms.com/docs/5.x/system/config.html#devmode
---

# craftcms-debug-exposure: CraftCMS Debug Methods Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FvC6Hh-oHTo4ZBiXTbmqKt7kvjao7NQgvBca8gy9S2xE04FDw-bjVsTfbAvv7JmYixK1ZXqXxaSxOcAk85ZSrUTKG1utay6Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CraftCMS
- **收录日期**：2026-02-03
- **PoC 状态**：Public

## 描述

Detected CraftCMS with devMode enabled, which exposed the Yii2 debug toolbar and sensitive information. This misconfiguration could have leaked database queries, session data, cookies, stack traces, CSRF tokens, and internal application details to unauthenticated users.

## PoC

```yaml
id: craftcms-debug-exposure

info:
  name: CraftCMS Debug Methods Exposed
  author: 0x_Akoko
  severity: medium
  description: |
    Detected CraftCMS with devMode enabled, which exposed the Yii2 debug toolbar and sensitive information. This misconfiguration could have leaked database queries, session data, cookies, stack traces, CSRF tokens, and internal application details to unauthenticated users.
  reference:
    - https://craftcms.com/docs/5.x/system/config.html#devmode
    - https://www.acunetix.com/vulnerabilities/web/craft-cms-development-mode-enabled/
  metadata:
    max-request: 3
    verified: true
    shodan-query: http.component:"Craft CMS"
    fofa-query: app="Craft-CMS"
  tags: craftcms,debug,misconfiguration,exposure,yii2,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/actions/debug/default/index"
      - "{{BaseURL}}/actions/debug/default/toolbar"
      - "{{BaseURL}}/actions/debug/default/view"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "Yii Debugger", "yii-debug-toolbar", "Available Debug Data")'
          - 'contains(header, "Craft CMS") || contains(body, "cpresources")'
        condition: and
# digest: 4b0a00483046022100dbe710db81ac7ab1edb83701899396e80ecc6002ea2e4458140df051ba0e7ee702210096c99d17020b856b69c5b075b45b493c0bc007184f1e8078b607db8d1e44a549:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_craftcms-debug-exposure-craftcms-debug-methods-exposed.yaml`](../../pocs/2026/2026_craftcms-debug-exposure-craftcms-debug-methods-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/craftcms-debug-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/craftcms-debug-methods-exposed_28744
- https://craftcms.com/knowledge-base/what-dev-mode-does
- https://www.acunetix.com/vulnerabilities/web/craft-cms-development-mode-enabled/
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-xgb7CW3N
- https://craftcms.com/docs/5.x/system/config.html#devmode
