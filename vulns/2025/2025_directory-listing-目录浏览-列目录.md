---
title: 'directory-listing: 目录浏览 列目录'
cve: ''
severity: 低危
type: ''
vendor: ''
product: directory-listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/RBl-6vx4HqaRvDm6WiINgQ2uB5YZJfLXO8E7QGNfMpJzDdrxsyFHQTjfamyxbr_voWKsJI5PzbJJv2hJ49k
references:
- https://zhuanlan.zhihu.com/p/617576330
- https://blog.csdn.net/heiantianshi1/article/details/46723261
- https://www.cnblogs.com/wlfsky/p/10570078.html
- https://vulwiki.readthedocs.io/zh_CN/latest/web/dirtraversal/
- https://learn.microsoft.com/zh-cn/iis/configuration/system.webserver/directorybrowse
- https://cblog.gm7.org/docs/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/WEB%E6%BC%8F%E6%B4%9E/%E5%88%97%E7%9B%AE%E5%BD%95%E6%BC%8F%E6%B4%9E/
- https://www.aptive.co.uk/blog/what-is-directory-listing/
- https://portswigger.net/kb/issues/00600100_directory-listing
- https://blog.csdn.net/weixin_39934520/article/details/106343097
- https://www.vul-wiki.org/vulnerability/config/directory-listing.html
---

# directory-listing: 目录浏览 列目录

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RBl-6vx4HqaRvDm6WiINgQ2uB5YZJfLXO8E7QGNfMpJzDdrxsyFHQTjfamyxbr_voWKsJI5PzbJJv2hJ49k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：directory-listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

目录浏览 列目录当目录浏览功能开启时，攻击者可以通过访问目录路径来查看目录下的文件列表。

## PoC

```yaml
id: directory-listing

info:
  name: 目录浏览 列目录
  author: zan8in
  severity: info
  verified: true
  description: |-
    目录浏览 列目录
    当目录浏览功能开启时，攻击者可以通过访问目录路径来查看目录下的文件列表。
  tags: directory-listing,disclosure
  created: 2023/10/29

rules:
  r0:
    request:
      method: GET
      path: /images
      follow_redirects: true
    expression: response.status == 200  && response.body.bcontains(b'<title>Index of /images</title>') && response.body.bcontains(b'<h1>Index of /images</h1>')
  r1:
    request:
      method: GET
      path: /js
      follow_redirects: true
    expression: response.status == 200  && response.body.bcontains(b'<title>Index of /js</title>') && response.body.bcontains(b'<h1>Index of /js</h1>')
  r2:
    request:
      method: GET
      path: /css
      follow_redirects: true
    expression: response.status == 200  && response.body.bcontains(b'<title>Index of /css</title>') && response.body.bcontains(b'<h1>Index of /css</h1>')
expression: r0() || r1() || r2()
```

独立文件：[`pocs/2025/2025_directory-listing-目录浏览-列目录.yaml`](../../pocs/2025/2025_directory-listing-目录浏览-列目录.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/directory-listing.yaml
- https://zhuanlan.zhihu.com/p/617576330
- https://blog.csdn.net/heiantianshi1/article/details/46723261
- https://www.cnblogs.com/wlfsky/p/10570078.html
- https://vulwiki.readthedocs.io/zh_CN/latest/web/dirtraversal/
- https://learn.microsoft.com/zh-cn/iis/configuration/system.webserver/directorybrowse
- https://cblog.gm7.org/docs/%E6%B8%97%E9%80%8F%E6%B5%8B%E8%AF%95/WEB%E6%BC%8F%E6%B4%9E/%E5%88%97%E7%9B%AE%E5%BD%95%E6%BC%8F%E6%B4%9E/
- https://www.aptive.co.uk/blog/what-is-directory-listing/
- https://portswigger.net/kb/issues/00600100_directory-listing
- https://blog.csdn.net/weixin_39934520/article/details/106343097
- https://www.vul-wiki.org/vulnerability/config/directory-listing.html
