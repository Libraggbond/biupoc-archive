---
title: 指挥调度管理平台setkvpairs.php存在未授权SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2025-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DTzlOGlBjxpRO3LGA-Syxqhxd7L-7fAmwCx3yYCYm0xAD0FSxDIZoKri3tfwReHCYO9-1F4amyP6X_Vvn-saiKHZWiP5HYi-laC1owkq4kYhjOCTDbOmXuP3jhyrC6w
references:
- https://ddpoc.com/DVB-2025-9083.html
---

# 指挥调度管理平台setkvpairs.php存在未授权SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DTzlOGlBjxpRO3LGA-Syxqhxd7L-7fAmwCx3yYCYm0xAD0FSxDIZoKri3tfwReHCYO9-1F4amyP6X_Vvn-saiKHZWiP5HYi-laC1owkq4kYhjOCTDbOmXuP3jhyrC6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2025-04-16
- **PoC 状态**：Not yet public

## 描述

指挥调度管理平台的 setkvpairs.php文件存在 SQL 注入漏洞，攻击者可通过构造恶意请求参数（如 GET/POST 数据）注入非法 SQL代码，从而绕过身份验证、窃取数据库敏感信息或执行任意数据库操作。该漏洞源于代码层未对用户输入进行严格的参数化过滤或预编译处理，存在较高的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9083.html
