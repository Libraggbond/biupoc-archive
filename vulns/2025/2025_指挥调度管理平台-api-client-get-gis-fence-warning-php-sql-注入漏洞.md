---
title: 指挥调度管理平台 /api/client/get_gis_fence_warning.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 指挥调度管理平台
published: '2025-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7LPGtKhM9j19CA6O8pWUcCzYzO14goMCnF0msEbdPGi4lpbYWcczqnEqENXdChlf7kZ8e_OUszCST39FEarlqJ0-7qts5VjVqVyLcXv_xWEQPItAUqw4LEOLGbcqLhMqaWdKM41ppqJTLQ
references:
- https://github.com/DMW11525708/wiki
- https://blog.csdn.net/m0_74402888/article/details/142290167
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadgps.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 指挥调度管理平台 /api/client/get_gis_fence_warning.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7LPGtKhM9j19CA6O8pWUcCzYzO14goMCnF0msEbdPGi4lpbYWcczqnEqENXdChlf7kZ8e_OUszCST39FEarlqJ0-7qts5VjVqVyLcXv_xWEQPItAUqw4LEOLGbcqLhMqaWdKM41ppqJTLQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：指挥调度管理平台
- **收录日期**：2025-09-26
- **PoC 状态**：Not yet public

## 描述

指挥调度管理平台是一个专业针对通信行业的管理平台。该产品旨在提供高效的指挥调度喝管理解决方案，以帮助通信运营商或相关机构实现更好的运营效率和服务质量。该平台提供强大的指挥调度功能，可以实时监控和管理通信网络设备、维护人员和工作任务等。用户可以通过该平台发送指令、调度人员、分配任务。指挥调度平台get_gis_fence_warning存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/DMW11525708/wiki
- https://blog.csdn.net/m0_74402888/article/details/142290167
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://github.com/adysec/POC/blob/main/wpoc/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1/%E7%A6%8F%E5%BB%BA%E7%A7%91%E7%AB%8B%E8%AE%AF%E9%80%9A%E4%BF%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%8C%87%E6%8C%A5%E8%B0%83%E5%BA%A6%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0uploadgps.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
