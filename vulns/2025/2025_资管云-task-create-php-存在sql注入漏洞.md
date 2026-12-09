---
title: 资管云 task.create.php 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 资管云
published: '2025-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cm9nmegiaWeJZOwdum_zVUMoYMp5kdgPoH_cFvl-cJeOWYJsrLK0eU0D_3_zisufVeBh8uS0UBbuYhet1pKALNCTbEBrC8vo9vU
references:
- https://ddpoc.com/DVB-2025-10242.html
- https://www.gm7.org/archives/100046
- https://www.wlaqsys.com/archives/12304
---

# 资管云 task.create.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cm9nmegiaWeJZOwdum_zVUMoYMp5kdgPoH_cFvl-cJeOWYJsrLK0eU0D_3_zisufVeBh8uS0UBbuYhet1pKALNCTbEBrC8vo9vU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：资管云
- **收录日期**：2025-09-25
- **PoC 状态**：Not yet public

## 描述

资管云 task.create.php接口存在SQL注入漏洞，攻击者对指定的参数进行构造恶意请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10242.html
- https://www.gm7.org/archives/100046
- https://www.wlaqsys.com/archives/12304
