---
title: OwnCloud for iOS 安全绕过漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apple
product: OwnCloud for iOS
published: '2015-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gcDBvwR3YyEiUrxh-liwY2nanIaK_z7v0k5FAcTfHdzKpgKOlbJPX4RJG7nEq83-J98qjzsGGBXISIsE
references: []
---

# OwnCloud for iOS 安全绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gcDBvwR3YyEiUrxh-liwY2nanIaK_z7v0k5FAcTfHdzKpgKOlbJPX4RJG7nEq83-J98qjzsGGBXISIsE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：OwnCloud for iOS
- **收录日期**：2015-10-28
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案。该方案提供文件管理、音乐存储、日历等功能。OwnCloud iOS Library是一个OwnCloud iOS库，可实现与OwnCloud服务器通信。AFNetworking是Alamofire软件基金会负责维护的一套iOS和OS X网络框架。 OwnCloud iOS Library中使用的AFNetworking framework 2.5.3之前版本的默认的AFSecurityPolicy.validatesDomainName for AFSSLPinningModeNone配置中存在安全漏洞，该漏洞源于程序没有正确验证X.509证书。攻击者可借助任意有效的证书利用该漏洞实施中间人攻击，欺骗SSL服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
