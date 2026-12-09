---
title: 'wordpress-login: WordPress login'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: WordPress
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/wordpress-login.yaml
biupoc_url: https://poc.biu.life/ti/oQ1vhuf8_zbPJGj2HXtb62dKAJohqU5m1SXhLSMeVqy54Bb6RcZZ2jceFqbHuUU1Qw
references:
- https://wordpress.com/log-in/
- https://login.wordpress.org/
- https://help.dreamhost.com/hc/en-us/articles/360001310966-How-to-log-into-your-WordPress-site
- https://wordpress.com/support/log-in-to-wordpress-com/
- https://jetpack.com/resources/how-to-log-in-to-a-wordpress-site/
- https://www.godaddy.com/help/sign-in-to-wordpress-6734
- https://kinsta.com/blog/wordpress-login-url/
- https://wpengine.com/blog/wordpress-login-url/
- https://www.wpbeginner.com/wp-tutorials/how-to-fix-wordpress-login-page-refreshing-and-redirecting-issue/
- https://learn.wordpress.org/lesson/how-to-log-in-with-wp-admin/
---

# wordpress-login: WordPress login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oQ1vhuf8_zbPJGj2HXtb62dKAJohqU5m1SXhLSMeVqy54Bb6RcZZ2jceFqbHuUU1Qw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：WordPress
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="WordPress"

## PoC

```yaml
id: wordpress-login

info:
  name: WordPress login
  author: its0x08
  severity: info
  verfied: true
  description: |-
    fofa: app="WordPress"
  tags: wordpress,login
  created: 2023/11/13

rules:
  r0:
    request:
      method: GET
      path: /wp-login.php
    expression: response.status == 200 && (response.body.ibcontains(b'WordPress</title>') || response.body.bcontains(b'/wp-login.php?action=lostpassword">Lost your password?</a>') || response.body.bcontains(b'<form name="loginform" id="loginform" action="{{hosturl}}/wp-login.php" method="post">'))
expression: r0()
```

独立文件：[`pocs/2025/2025_wordpress-login-wordpress-login.yaml`](../../pocs/2025/2025_wordpress-login-wordpress-login.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/wordpress-login.yaml
- https://wordpress.com/log-in/
- https://login.wordpress.org/
- https://help.dreamhost.com/hc/en-us/articles/360001310966-How-to-log-into-your-WordPress-site
- https://wordpress.com/support/log-in-to-wordpress-com/
- https://jetpack.com/resources/how-to-log-in-to-a-wordpress-site/
- https://www.godaddy.com/help/sign-in-to-wordpress-6734
- https://kinsta.com/blog/wordpress-login-url/
- https://wpengine.com/blog/wordpress-login-url/
- https://www.wpbeginner.com/wp-tutorials/how-to-fix-wordpress-login-page-refreshing-and-redirecting-issue/
- https://learn.wordpress.org/lesson/how-to-log-in-with-wp-admin/
