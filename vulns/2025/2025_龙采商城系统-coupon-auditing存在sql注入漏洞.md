---
title: 龙采商城系统 /coupon/auditing存在SQL注入漏洞
cve: ''
severity: 低危
type: SQL注入
vendor: ''
product: 龙采商城系统
published: '2025-04-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6YKXI6Wei-UUHj9JIOomW-7FUgvuBqlFjRMsNDqXgJmhV-Ch3va47IQ3Mux9bolCfkgsJW4f07ugVzb4jCw9ZoYw0jh5wnth2AUwng2GUeQY4tA
references:
- https://www.ddpoc.com/DVB-2025-9076.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4255748.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://ddpoc.com/DVB-2025-8769.html
---

# 龙采商城系统 /coupon/auditing存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6YKXI6Wei-UUHj9JIOomW-7FUgvuBqlFjRMsNDqXgJmhV-Ch3va47IQ3Mux9bolCfkgsJW4f07ugVzb4jCw9ZoYw0jh5wnth2AUwng2GUeQY4tA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SQL注入
- **影响产品**：龙采商城系统
- **收录日期**：2025-04-15
- **PoC 状态**：Not yet public

## 描述

龙采科技集团有限责任公司龙采商城系统新人礼包权限开关处存在未授权SQL注入，可直接无需登录后台即可暴露出数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9076.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4255748.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://ddpoc.com/DVB-2025-8769.html
