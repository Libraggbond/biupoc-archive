---
title: ECShop user.php-宽字节注入漏洞
cve: ''
severity: 高危
type: 代码注入
vendor: ''
product: SHOP++
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5WtYnSfwXaP1teG2WGJYSRgfBkWlXGwiTgBqMFJAvh5_bF8x1CiCAPMz2DjGPFeXe90JIvEGg5vKfZYfOI4MOA
references:
- https://www.ddpoc.com/DVB-2021-946.html
---

# ECShop user.php-宽字节注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5WtYnSfwXaP1teG2WGJYSRgfBkWlXGwiTgBqMFJAvh5_bF8x1CiCAPMz2DjGPFeXe90JIvEGg5vKfZYfOI4MOA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码注入
- **影响产品**：SHOP++
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ECShop 【涉及版本】2.7.3 【漏洞描述】该系统网站根目录下的user.php代码，在调用远程函数的同时display赋值的地方可以直接插入恶意的sql注入语句，导致可以查询mysql数据库里的内容并写入数据到网站配置文件当中，或者可以让数据库远程下载文件到网站目录当中去。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-946.html
