---
title: OwnCloud 本地任意代码执行漏洞
cve: ''
severity: 低危
type: 远程代码执行
vendor: owncloud
product: OwnCloud
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wxistZoigiGnrmg6dyjWbLb_zDQKUw41p7s8F8ZXt_njav40eM7xDrD9d81Ldvw-hljtGkG2RJT_HRSGM96VaDCC
references: []
---

# OwnCloud 本地任意代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wxistZoigiGnrmg6dyjWbLb_zDQKUw41p7s8F8ZXt_njav40eM7xDrD9d81Ldvw-hljtGkG2RJT_HRSGM96VaDCC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程代码执行
- **影响产品**：OwnCloud
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案。该方案提供文件管理、音乐存储、日历等功能。 OwnCloud 2.2.3之前的版本中存在本地任意代码执行漏洞，该漏洞源于程序没有充分过滤用户提交的输入。本地攻击者利用该漏洞在受影响的应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
