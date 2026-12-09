---
title: 'ikuai-login-panel: iKuai 登录爱快流控路由登录页面'
cve: ''
severity: 低危
type: ''
vendor: ''
product: iKuai
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/ikuai-login-panel.yaml
biupoc_url: https://poc.biu.life/ti/X8RRX35zm6h0gOjNA5VBg6_aVb-DOh4CpMhrPOCHUxU8vXhbEM-49Hels-mRfrdfh1L3opj9ZDxNP_u10eHjvxhqoswvxOeRzyA0_9oDeiY59fg
references:
- https://www.ikuai8.com/
- https://yun.ikuai8.com/
- https://www.ikuai8.com/zhic/cjwt/xs/web-2.html
- https://www.ikuai8.com/zhic/cjwt/xs/2022-07-28-07-18-06.html
- https://github.com/AlistGo/Alist-ikuai
- https://github.com/dzhuang/PyIKuaiClient
- https://github.com/wojiushixiaobai/ikuai-api
- https://www.ddosi.org/afrog/
- https://en.ipshu.com/router-brand/iKuai
- https://cloud.ikuai8.com/
---

# ikuai-login-panel: iKuai 登录爱快流控路由登录页面

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X8RRX35zm6h0gOjNA5VBg6_aVb-DOh4CpMhrPOCHUxU8vXhbEM-49Hels-mRfrdfh1L3opj9ZDxNP_u10eHjvxhqoswvxOeRzyA0_9oDeiY59fg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：iKuai
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: title="登录爱快流控路由"

## PoC

```yaml
id: ikuai-login-panel

info:
  name: iKuai 登录爱快流控路由登录页面
  author: zan8in
  severity: info
  description: |-
    fofa: title="登录爱快流控路由"
  tags: iKuai,login,panel
  created: 2024/01/09

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.status == 200 && response.body.bcontains(b'<title>登录爱快流控路由')
expression: r0()
```

独立文件：[`pocs/2025/2025_ikuai-login-panel-ikuai-登录爱快流控路由登录页面.yaml`](../../pocs/2025/2025_ikuai-login-panel-ikuai-登录爱快流控路由登录页面.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/ikuai-login-panel.yaml
- https://www.ikuai8.com/
- https://yun.ikuai8.com/
- https://www.ikuai8.com/zhic/cjwt/xs/web-2.html
- https://www.ikuai8.com/zhic/cjwt/xs/2022-07-28-07-18-06.html
- https://github.com/AlistGo/Alist-ikuai
- https://github.com/dzhuang/PyIKuaiClient
- https://github.com/wojiushixiaobai/ikuai-api
- https://www.ddosi.org/afrog/
- https://en.ipshu.com/router-brand/iKuai
- https://cloud.ikuai8.com/
