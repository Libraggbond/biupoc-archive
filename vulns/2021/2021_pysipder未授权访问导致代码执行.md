---
title: PySipder未授权访问导致代码执行
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: PySipder
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PMxwA_LyhkfOAa3I7PDc5XXQwHoRWexlqGxRYDQ5C_Nc_Eqplze99R-oJrCGXHbFCU_4gc2EFAxWn1R93ZjtWhyrHYg
references:
- https://www.ddpoc.com/DVB-2021-2243.html
---

# PySipder未授权访问导致代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PMxwA_LyhkfOAa3I7PDc5XXQwHoRWexlqGxRYDQ5C_Nc_Eqplze99R-oJrCGXHbFCU_4gc2EFAxWn1R93ZjtWhyrHYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：PySipder
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

PySipder是一个Python爬虫程序， 使用Python编写脚本，提供强大的API Python、强大的WebUI和脚本编辑器、任务监控和项目管理和结果查看等。PySipder如果存在未授权访问，由于PySipder还带一个webui的界面，可以调度爬虫调试代码，因此攻击者可构造恶意http请求获取服务器权限，请及时关闭webui的访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2243.html
