---
title: OwnCloud Server 拒绝服务漏洞
cve: ''
severity: 中危
type: 拒绝服务
vendor: ''
product: ownCloud Server
published: '2015-10-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O4SpCuvxEXEhDHUy8zQvW8avR2idupzLSj_BMRF_b0lZDDKLoaus8rm_q8_9kZfIEqGmgJEAEJ4IGPY
references: []
---

# OwnCloud Server 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O4SpCuvxEXEhDHUy8zQvW8avR2idupzLSj_BMRF_b0lZDDKLoaus8rm_q8_9kZfIEqGmgJEAEJ4IGPY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：ownCloud Server
- **收录日期**：2015-10-22
- **PoC 状态**：Not yet public

## 描述

OwnCloud是德国OwnCloud公司的一套免费且开源的个人云存储解决方案；OwnCloud Server是一个服务器版。filename sanitization是其中的一个文件处理组件。 OwnCloud Server的filename sanitization组件中存在安全漏洞，该漏洞源于程序没有正确处理传递到数组中的‘$_GET’参数。远程攻击者可借助特制的端点文件名称利用该漏洞造成拒绝服务（无限循环和日志文件资源消耗）。以下版本受到影响：OwnCloud Server 6.0.8之前版本，7.0.6之前7.0.x版本，8.0.4之前8.0.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
