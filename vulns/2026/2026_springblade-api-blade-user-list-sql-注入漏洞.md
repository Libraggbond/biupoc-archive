---
title: SpringBlade /api/blade-user/list SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: spring
product: SpringBlade
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NN2IaCu5ZcCttYyaVH4dERPW6jZghANDy4-zuRXr9yo6_tVm-XKicsTEkeQnIAnePJYvytv74OhlbeFXM59ju241x6uweXrm
references:
- https://mvip.tophant.com/detail/1900005952493588480
- https://www.lmboke.com/archives/springblade-export-user-sql-zhu-ru-lou-dong
- https://blog.csdn.net/wan___she__pi/article/details/138042145
- https://www.ddpoc.com/DVB-2024-6364.html
- https://s31k31.github.io/2020/08/01/SpringBlade_SQLi/
- https://developer.cloud.tencent.com/article/2396262
- https://comate.baidu.com/zh/page/bffacdpetny
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/SpringBlade/SpringBlade%E7%B3%BB%E7%BB%9Fmenu%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2572105.html
- https://cloud.tencent.com/developer/article/2396262
- https://github.com/adysec/POC/blob/main/wpoc/SpringBlade/SpringBlade%20export-user%20SQL%20%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# SpringBlade /api/blade-user/list SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NN2IaCu5ZcCttYyaVH4dERPW6jZghANDy4-zuRXr9yo6_tVm-XKicsTEkeQnIAnePJYvytv74OhlbeFXM59ju241x6uweXrm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SpringBlade
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

SpringBlade是由chillzhuang开发的一款企业级快速开发平台，基于Spring Boot和Spring Cloud微服务架构构建，提供用户管理、权限管理、租户管理等核心功能，广泛应用于企业级信息化建设场景。SpringBlade /api/blade-user/list 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mvip.tophant.com/detail/1900005952493588480
- https://www.lmboke.com/archives/springblade-export-user-sql-zhu-ru-lou-dong
- https://blog.csdn.net/wan___she__pi/article/details/138042145
- https://www.ddpoc.com/DVB-2024-6364.html
- https://s31k31.github.io/2020/08/01/SpringBlade_SQLi/
- https://developer.cloud.tencent.com/article/2396262
- https://comate.baidu.com/zh/page/bffacdpetny
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/SpringBlade/SpringBlade%E7%B3%BB%E7%BB%9Fmenu%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2572105.html
- https://cloud.tencent.com/developer/article/2396262
- https://github.com/adysec/POC/blob/main/wpoc/SpringBlade/SpringBlade%20export-user%20SQL%20%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
