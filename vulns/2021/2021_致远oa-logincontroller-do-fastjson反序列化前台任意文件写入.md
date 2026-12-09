---
title: 致远OA loginController.do fastjson反序列化前台任意文件写入
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 致远
product: 致远OA
published: '2021-10-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VOGKuBHPJkZjAyIzkNSyyIYLcgCSumXYz2a5anZXRUobYZk2V8kZEKC-Fqkq6uqy99w6NgFtP9UtaetRsfC8DxQ9cRtX9La35q3epuxJLOA5kBcfHKDsdAG7otcxut-arWVD
references:
- https://www.ddpoc.com/DVB-2021-2895.html
---

# 致远OA loginController.do fastjson反序列化前台任意文件写入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VOGKuBHPJkZjAyIzkNSyyIYLcgCSumXYz2a5anZXRUobYZk2V8kZEKC-Fqkq6uqy99w6NgFtP9UtaetRsfC8DxQ9cRtX9La35q3epuxJLOA5kBcfHKDsdAG7otcxut-arWVD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：致远OA
- **收录日期**：2021-10-08
- **PoC 状态**：Not yet public

## 描述

致远OA loginController.do 存在fastjson反序列化，攻击者可在前台根据网站的绝对路径写入任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2895.html
