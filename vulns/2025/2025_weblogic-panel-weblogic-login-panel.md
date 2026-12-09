---
title: 'weblogic-panel: Weblogic Login Panel'
cve: ''
severity: 低危
type: ''
vendor: oracle
product: Weblogic
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/weblogic-panel.yaml
biupoc_url: https://poc.biu.life/ti/dUjEEJU5O-opFMiMOcL72a5fi_sHvzjKslpZiH5tyxueDBYE1GEkwIW_TfjwkS3yhxvS
references:
- https://s4e.io/tools/oracle-weblogic-panel-detection-scanner
- https://s4e.io/tools/oracle-weblogic-server-panel-detection-scanner
- https://docs.oracle.com/en/middleware/standalone/weblogic-server/14.1.1.0/intro/adminconsole.html
- https://oracle.github.io/weblogic-remote-console/
- https://github.com/oracle/weblogic-remote-console
- https://docs.oracle.com/en/solutions/wls-on-prem-to-oci/access-weblogic-admin-console.html
- https://blog.devgenius.io/getting-started-with-weblogic-administration-console-1f81c06fc3dc
- https://stackoverflow.com/questions/52595590/how-to-login-to-the-weblogic-admin-console-in-code
- https://hrportal.disys.com/console/login/LoginForm.jsp
- https://webss01.enesco.com/console
---

# weblogic-panel: Weblogic Login Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dUjEEJU5O-opFMiMOcL72a5fi_sHvzjKslpZiH5tyxueDBYE1GEkwIW_TfjwkS3yhxvS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Weblogic
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

shodan: product:"Oracle Weblogic"

## PoC

```yaml
id: weblogic-panel

info:
  name: Weblogic Login Panel
  author: bing0o,meme-lord
  severity: info
  verified: true
  description: |-
    shodan: product:"Oracle Weblogic"
  tags: weblogic,panel
  created: 2023/11/13

set:
  randstr: randomLowercase(10)
rules:
  r0:
    request:
      method: GET
      path: /console/login/LoginForm.jsp
    expression: |
      response.status == 200 && ("WebLogic Server Version: (.*?)<".bmatches(response.body) || "WebLogic Server 版本: (.*?)<".bmatches(response.body))
  r1:
    request:
      method: GET
      path: /{{randstr}}
    expression: |
      response.status == 404 &&
      response.body.bcontains(b'Error 404--Not Found') &&
      response.body.bcontains(b'From RFC 2068')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_weblogic-panel-weblogic-login-panel.yaml`](../../pocs/2025/2025_weblogic-panel-weblogic-login-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/weblogic-panel.yaml
- https://s4e.io/tools/oracle-weblogic-panel-detection-scanner
- https://s4e.io/tools/oracle-weblogic-server-panel-detection-scanner
- https://docs.oracle.com/en/middleware/standalone/weblogic-server/14.1.1.0/intro/adminconsole.html
- https://oracle.github.io/weblogic-remote-console/
- https://github.com/oracle/weblogic-remote-console
- https://docs.oracle.com/en/solutions/wls-on-prem-to-oci/access-weblogic-admin-console.html
- https://blog.devgenius.io/getting-started-with-weblogic-administration-console-1f81c06fc3dc
- https://stackoverflow.com/questions/52595590/how-to-login-to-the-weblogic-admin-console-in-code
- https://hrportal.disys.com/console/login/LoginForm.jsp
- https://webss01.enesco.com/console
