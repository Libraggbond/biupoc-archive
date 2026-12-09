---
title: 泛微E-Office /eoffice10/server/public/api/attachment/atuh-file 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 泛微
product: 泛微E Office
published: '2024-04-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fwZTGssuBT9jEQmMumR1F0zWCVL-HS2NRbM_BqHv4Kcyf74DxXzqFPttXAghhgG5KH26GZBddPhk2dtbK4TRf3vx1AwpuzmVg81Uy6Yl4TNkUJaOBaUkNjj3iUdZztG7Oepjf-2Glhef
references:
- https://gobysec.net/updates#Weaver-E
---

# 泛微E-Office /eoffice10/server/public/api/attachment/atuh-file 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fwZTGssuBT9jEQmMumR1F0zWCVL-HS2NRbM_BqHv4Kcyf74DxXzqFPttXAghhgG5KH26GZBddPhk2dtbK4TRf3vx1AwpuzmVg81Uy6Yl4TNkUJaOBaUkNjj3iUdZztG7Oepjf-2Glhef) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：泛微E Office
- **收录日期**：2024-04-02
- **PoC 状态**：Not yet public

## 描述

漏洞的关键在于系统处理上传的PHAR文件时存在缺陷。攻击者能够上传伪装的PHAR文件到服务器，利用PHP处理PHAR文件时自动进行的反序列化机制来触发远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver-E
