---
title: Panabit流量分析管理系统libres_syn_delete.php文件命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Panabit流量分析管理系统
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wcjW6knTP3QYBow1_hHW-iI2J39Wr8Mp0bZqlhLYLuoZ_aX0nsEgsy6bNk8HmeGe-sot0JDmpXl_-EIzmoqh_8LTHwiKjTKGNyPcj3uoBz_bq4OlGdVkdGb05Vc8P39lybKCq-tVIA
references:
- https://gobysec.net/updates#Panabit
---

# Panabit流量分析管理系统libres_syn_delete.php文件命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wcjW6knTP3QYBow1_hHW-iI2J39Wr8Mp0bZqlhLYLuoZ_aX0nsEgsy6bNk8HmeGe-sot0JDmpXl_-EIzmoqh_8LTHwiKjTKGNyPcj3uoBz_bq4OlGdVkdGb05Vc8P39lybKCq-tVIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Panabit流量分析管理系统
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

Panabit是集流量采集、应用分析、带宽管理于一体的服务器软件系统。Panabit流量分析管理系统存在命令执行漏洞。漏洞位于/content-apply/libres_syn_delete.php，提交三个变量让token变量不为空，id不为空、大于且不等于0，通过if判断，然后控制变量host，拼接到cmd中代入exec函数中执行，攻击者可通过该漏洞在服务器端任意执行代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Panabit
