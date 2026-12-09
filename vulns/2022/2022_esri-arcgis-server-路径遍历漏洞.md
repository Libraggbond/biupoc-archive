---
title: Esri ArcGIS Server 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Esri ArcGIS
published: '2022-12-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aVXa3ZVJH1tAoarcn9vx7MukNUJdr6rEGP6HUJrcnjlAIp-6Ou9o5UR0IHw7EJ3na1UYsx7hsUKHHtZWHLA
references:
- https://stack.chaitin.com/vuldb/detail/e33c8ec4-f7fc-4742-8185-f21cd1969bbb
---

# Esri ArcGIS Server 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aVXa3ZVJH1tAoarcn9vx7MukNUJdr6rEGP6HUJrcnjlAIp-6Ou9o5UR0IHw7EJ3na1UYsx7hsUKHHtZWHLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Esri ArcGIS
- **收录日期**：2022-12-29
- **PoC 状态**：Not yet public

## 描述

Esri ArcGIS Server是美国环境系统研究所（Esri）公司的一个面向Web的可用于提供地理位置服务的企业级软件平台。 Esri ArcGIS Server 10.9.1及之前版本存在安全漏洞，该漏洞源于存在路径遍历漏洞，可能允许未经身份验证的远程攻击者遍历文件系统以访问预期目录之外的文件，导致敏感站点配置信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e33c8ec4-f7fc-4742-8185-f21cd1969bbb
