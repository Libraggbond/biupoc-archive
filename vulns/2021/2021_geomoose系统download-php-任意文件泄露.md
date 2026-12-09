---
title: GeoMoose系统download.php-任意文件泄露
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: GeoMoose
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8VFpYYty8EPnTigwAW6SmvUj5cquPnyo5KsRB85AzPcdd9yjVQmzVVr-7kXfEOulUdW4-qD8i004qGIdHWNFQ3Ls4lESt5eI
references:
- https://www.ddpoc.com/DVB-2021-252.html
---

# GeoMoose系统download.php-任意文件泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8VFpYYty8EPnTigwAW6SmvUj5cquPnyo5KsRB85AzPcdd9yjVQmzVVr-7kXfEOulUdW4-qD8i004qGIdHWNFQ3Ls4lESt5eI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：GeoMoose
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】GeoMoose 【涉及版本】GeoMOOSE<2.9.2 【漏洞描述】GeoMOOSE是一个Web客户端的JavaScript框架，用于显示分布制图数据。GeoMOOSE拥有多项优势，包括模块化，可配置性，并提供了一系列的软件包的核心功能的。当GeoMOOSE版本低于2.9.2时，/php/download.php页面的参数可直接输入../字符进行目录跳转，读取所有的系统敏感文件，对系统安全造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-252.html
