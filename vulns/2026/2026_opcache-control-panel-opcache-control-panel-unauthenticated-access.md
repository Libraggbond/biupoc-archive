---
title: 'opcache-control-panel: Opcache control Panel - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Opcache Control Panel
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-opcache-control-panel.yaml
biupoc_url: https://poc.biu.life/ti/tVq0_eIeQOzWjSs-jpJfcO98h1dEfJcE28Pw-D_UigocrVclx4C_0J_Gkm2BMmCHANb-gqLBNrbWTsKdNXm-_keC-SR9dxOoDyQz5myGTXLb
references:
- https://www.acunetix.com/vulnerabilities/web/php-opcache-gui-publicly-accessible/
- https://github.com/hill-98/opcache-panel
- https://gist.github.com/ck-on/4959032
- https://github.com/mlazarov/ocp
- https://www.invicti.com/web-application-vulnerabilities/php-opcache-status-page-publicly-accessible
- https://github.com/PeeHaa/OpCacheGUI
- https://github.com/amnuts/opcache-gui
- https://github.com/GoSecure/php7-opcache-override
---

# opcache-control-panel: Opcache control Panel - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tVq0_eIeQOzWjSs-jpJfcO98h1dEfJcE28Pw-D_UigocrVclx4C_0J_Gkm2BMmCHANb-gqLBNrbWTsKdNXm-_keC-SR9dxOoDyQz5myGTXLb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Opcache Control Panel
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

Opcache control Panel is exposed.

## PoC

```yaml
id: opcache-control-panel

info:
  name: Opcache control Panel - Unauthenticated Access
  author: pussycat0x
  severity: medium
  description: Opcache control Panel is exposed.
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.title:"Opcache Control Panel"
  tags: misconfig,opcache,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/ocp.php"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Opcache Control Panel", "Reset", "Files")'
        condition: and
# digest: 4a0a00473045022100de1fceae2e93fe88f010f46db2232365fc3970d40fbb7e16e0999d601e475d5002205da6667fd6a11183928c271e98f24d0ca4469c0bfcbf870711994ef28e3c6450:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_opcache-control-panel-opcache-control-panel-unauthenticated-access.yaml`](../../pocs/2026/2026_opcache-control-panel-opcache-control-panel-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-opcache-control-panel.yaml
- https://www.acunetix.com/vulnerabilities/web/php-opcache-gui-publicly-accessible/
- https://github.com/hill-98/opcache-panel
- https://gist.github.com/ck-on/4959032
- https://github.com/mlazarov/ocp
- https://www.invicti.com/web-application-vulnerabilities/php-opcache-status-page-publicly-accessible
- https://github.com/PeeHaa/OpCacheGUI
- https://github.com/amnuts/opcache-gui
- https://github.com/GoSecure/php7-opcache-override
