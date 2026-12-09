---
title: 'mantisbt-anonymous-login: mantisbt - Anonymous Login'
cve: ''
severity: 中危
type: ''
vendor: mantisbt
product: mantisbt
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/mantisbt/mantisbt-anonymous-login.yaml
biupoc_url: https://poc.biu.life/ti/ZLKAsFCF9EkUYVv9xfICtia-PL2d_3fY7AW3rT9tKgHxUxXxAYEsQxRtuMKh31buYuqlOgWpD91YevK-EAk
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/mantisbt/mantisbt-anonymous-login.yaml
- https://mantisbt.org/wiki/doku.php/mantisbt:enabling_anonymous_access
- https://mantisbt.org/forums/viewtopic.php?t=1068
- https://support.mantishub.com/customizations/anon_access
- https://mantisbt.org/forums/viewtopic.php?t=24956
- https://mantisbt.org/forums/viewtopic.php?t=25002
- https://mantisbt.org/forums/viewtopic.php?t=9699
- https://mantisbt.org/forums/viewtopic.php?t=23950
- https://mantisbt.org/forums/viewtopic.php?t=21037
- https://mantisbt.org/docs/master/en-US/Admin_Guide/html/admin.config.misc.html
---

# mantisbt-anonymous-login: mantisbt - Anonymous Login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZLKAsFCF9EkUYVv9xfICtia-PL2d_3fY7AW3rT9tKgHxUxXxAYEsQxRtuMKh31buYuqlOgWpD91YevK-EAk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：mantisbt
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

mantisbt Anonymous login were discovered.

## PoC

```yaml
id: mantisbt-anonymous-login

info:
  name: mantisbt - Anonymous Login
  author: pussycat0x
  severity: medium
  description: |
    mantisbt Anonymous login were discovered.
  classification:
    cpe: cpe:2.3:a:mantisbt:mantisbt:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: mantisbt
    product: mantisbt
    shodan-query: http.favicon.hash:662709064
  tags: default-logins,anonymous,mantisbt,default-login,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/my_view_page.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"user-info">anonymous</span>'
          - 'My View'
          - 'Roadmap'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220044139056960bdde189f0be82e3932d8dcd52bebf82e78e3cb0ba1099c1b060e022100ee5001cf0811625f0358e965b3375e015fcfced200b13169261feee05e4de6f8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mantisbt-anonymous-login-mantisbt-anonymous-login.yaml`](../../pocs/2025/2025_mantisbt-anonymous-login-mantisbt-anonymous-login.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/mantisbt/mantisbt-anonymous-login.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/mantisbt/mantisbt-anonymous-login.yaml
- https://mantisbt.org/wiki/doku.php/mantisbt:enabling_anonymous_access
- https://mantisbt.org/forums/viewtopic.php?t=1068
- https://support.mantishub.com/customizations/anon_access
- https://mantisbt.org/forums/viewtopic.php?t=24956
- https://mantisbt.org/forums/viewtopic.php?t=25002
- https://mantisbt.org/forums/viewtopic.php?t=9699
- https://mantisbt.org/forums/viewtopic.php?t=23950
- https://mantisbt.org/forums/viewtopic.php?t=21037
- https://mantisbt.org/docs/master/en-US/Admin_Guide/html/admin.config.misc.html
