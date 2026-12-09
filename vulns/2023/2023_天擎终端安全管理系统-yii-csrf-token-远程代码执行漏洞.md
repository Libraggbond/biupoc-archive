---
title: 天擎终端安全管理系统 YII_CSRF_TOKEN 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 天擎终端安全管理系统
published: '2023-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YE3UP6H99mDX296FSBit88mhNuvGIS32Rf3_-9nI-Eyp6tNmiaKjsVH_LFe6u5zJcI9lPDQ-wAMEjDN1N32vF_3HNsaiiSlqJbJG0iA_KDgYISs0kjjIh6yEgPjcX2FVUQ
references:
- https://gobysec.net/updates#Tianqing
---

# 天擎终端安全管理系统 YII_CSRF_TOKEN 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YE3UP6H99mDX296FSBit88mhNuvGIS32Rf3_-9nI-Eyp6tNmiaKjsVH_LFe6u5zJcI9lPDQ-wAMEjDN1N32vF_3HNsaiiSlqJbJG0iA_KDgYISs0kjjIh6yEgPjcX2FVUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：天擎终端安全管理系统
- **收录日期**：2023-07-06
- **PoC 状态**：Not yet public

## 描述

奇安信天擎是奇安信集团旗下一款致力于一体化终端安全解决方案的终端安全管理系统（简称“天擎”）产品。奇安信天擎终端安全管理系统web部分使用yii框架 该版本框架自带反序列化入口点，攻击者可执行任意代码获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Tianqing
