---
title: 'jenkins-dashboard-unauth: Jenkins Dashboard 未授权访问'
cve: ''
severity: 高危
type: ''
vendor: jenkins
product: Jenkins Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/jenkins-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/6SzbsrZWSKX18fl_m-aLNK-KX6rsqVgOddEAqIhOza2L0XKeP_YfmJoF_XkLXIIAyigs_661N68d5018c-9XCJNhNSKtjkIlKqE
references:
- https://www.cnblogs.com/dxp5201/articles/16188335.html
- https://zhuanlan.zhihu.com/p/718857178
- https://blog.csdn.net/weixin_29325955/article/details/157824809
- https://www.cnblogs.com/rnss/p/13378182.html
- https://blog.csdn.net/weixin_54227009/article/details/130805973
- https://www.cnblogs.com/yuzly/p/11255609.html
- https://cloud.tencent.com/developer/article/2548278
- https://beaglesecurity.com/blog/vulnerability/unauthenticated-jenkin-dashboard.html
- https://www.getmonero.us/down/www.0-sec.org/0day/Jenkins/2.html
- https://mdr.skyeye.qianxin.com/forum/share/53
---

# jenkins-dashboard-unauth: Jenkins Dashboard 未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6SzbsrZWSKX18fl_m-aLNK-KX6rsqVgOddEAqIhOza2L0XKeP_YfmJoF_XkLXIIAyigs_661N68d5018c-9XCJNhNSKtjkIlKqE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jenkins Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jenkins Dashboard 未授权访问fofa: app="Jenkins"

## PoC

```yaml
id: jenkins-dashboard-unauth

info:
  name: Jenkins Dashboard 未授权访问
  author: zan8in
  severity: high
  verified: true
  description: |-
    Jenkins Dashboard 未授权访问
    fofa: app="Jenkins"
  tags: jenkins,unauth
  created: 2024/01/07

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.status == 200 && response.body.bcontains(b'Dashboard') && response.body.bcontains(b'Jenkins')
expression: r0()
```

独立文件：[`pocs/2025/2025_jenkins-dashboard-unauth-jenkins-dashboard-未授权访问.yaml`](../../pocs/2025/2025_jenkins-dashboard-unauth-jenkins-dashboard-未授权访问.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/jenkins-dashboard-unauth.yaml
- https://www.cnblogs.com/dxp5201/articles/16188335.html
- https://zhuanlan.zhihu.com/p/718857178
- https://blog.csdn.net/weixin_29325955/article/details/157824809
- https://www.cnblogs.com/rnss/p/13378182.html
- https://blog.csdn.net/weixin_54227009/article/details/130805973
- https://www.cnblogs.com/yuzly/p/11255609.html
- https://cloud.tencent.com/developer/article/2548278
- https://beaglesecurity.com/blog/vulnerability/unauthenticated-jenkin-dashboard.html
- https://www.getmonero.us/down/www.0-sec.org/0day/Jenkins/2.html
- https://mdr.skyeye.qianxin.com/forum/share/53
