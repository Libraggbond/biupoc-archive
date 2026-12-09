---
title: OwnCloud webdav 权限绕过致代码执行漏洞
cve: ''
severity: 严重
type: 鉴权绕过
vendor: ''
product: OwnCloud webdav
published: '2023-11-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/L9WxCvzNBYfh7OX9J2BHoFpLmawVFkkbpuJh2mx4qAGLec4nSLcWxdxH6-vQGs2qhrrKrbH8hxlULYep94qyzxwqYNM_85Ol2Di67g
references: []
---

# OwnCloud webdav 权限绕过致代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L9WxCvzNBYfh7OX9J2BHoFpLmawVFkkbpuJh2mx4qAGLec4nSLcWxdxH6-vQGs2qhrrKrbH8hxlULYep94qyzxwqYNM_85Ol2Di67g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：鉴权绕过
- **影响产品**：OwnCloud webdav
- **收录日期**：2023-11-23
- **PoC 状态**：Not yet public

## 描述

在ownCloud owncloud/core 10.13.1之前的版本中，存在一项漏洞。如果攻击者知道受害者的用户名，并且受害者未配置签名密钥，攻击者可以在未经身份验证的情况下访问、修改或删除任意文件。这是因为在文件所有者未配置签名密钥的情况下仍可以接受预签名URL。受影响的最早版本是10.6.0。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
