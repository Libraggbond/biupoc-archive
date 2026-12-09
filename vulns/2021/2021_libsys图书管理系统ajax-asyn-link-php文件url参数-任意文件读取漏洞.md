---
title: libsys图书管理系统ajax_asyn_link.php文件url参数-任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: libsys图书管理系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lUTCSlhHZ-9PGyyU1_y7nBpHlELYK-24jRK1Rsu0CLhhThN6EaH1qzSMprvNyqnd_UTM4s_KhH4mgfn4tlDojgMUc0-PM022yVJ5C2gJDiI1YM7gSH94Yz3li1N1CSZZu-9_A0jRWb3W45M
references:
- https://www.ddpoc.com/DVB-2021-1251.html
---

# libsys图书管理系统ajax_asyn_link.php文件url参数-任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lUTCSlhHZ-9PGyyU1_y7nBpHlELYK-24jRK1Rsu0CLhhThN6EaH1qzSMprvNyqnd_UTM4s_KhH4mgfn4tlDojgMUc0-PM022yVJ5C2gJDiI1YM7gSH94Yz3li1N1CSZZu-9_A0jRWb3W45M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：libsys图书管理系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】江苏汇文软件有限公司libsys图书管理系统 【漏洞描述】江苏汇文软件有限公司libsys图书管理系统/zplug/ajax_asyn_link.php文件url参数存在任意文件读取漏洞，/zplug/ajax_asyn_link.php?url=../../../../../../../../../../boot.ini还可以轻松读到系统配置文件，配合其它漏洞的综合利用，攻击者可以轻易的获取更高的权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1251.html
