---
title: SpringBlade /api/blade-log/api/list SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: spring
product: SpringBlade
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0hoc8_frt8m3A88Ro3wCTtHPz51aHVYOAzDd7TeAbt8p_cj8nJ7XvUmbPuw_ZOduPDOQhMkc2o_fj4ukwzNzTt2Z-7PZxb0
references:
- https://github.com/chillzhuang/SpringBlade/issues/9
- https://s31k31.github.io/2020/08/01/SpringBlade_SQLi/
- https://www.ddpoc.com/DVB-2024-6364.html
- https://nvd.nist.gov/vuln/detail/CVE-2020-16165
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/SpringBlade/SpringBlade%20blade-log%E5%AD%98%E5%9C%A8SQL%20%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2572105.html
- https://cloud.tencent.com/developer/article/2396479
- https://blog.csdn.net/yxr520yj/article/details/144958349
---

# SpringBlade /api/blade-log/api/list SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0hoc8_frt8m3A88Ro3wCTtHPz51aHVYOAzDd7TeAbt8p_cj8nJ7XvUmbPuw_ZOduPDOQhMkc2o_fj4ukwzNzTt2Z-7PZxb0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SpringBlade
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

SpringBlade是由chillzhuang开发的一款企业级快速开发平台，基于Spring Boot和Spring Cloud微服务架构构建，提供日志管理、API监控、运维审计等功能，广泛应用于企业级信息化建设场景。SpringBlade /api/blade-log/api/list 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/chillzhuang/SpringBlade/issues/9
- https://s31k31.github.io/2020/08/01/SpringBlade_SQLi/
- https://www.ddpoc.com/DVB-2024-6364.html
- https://nvd.nist.gov/vuln/detail/CVE-2020-16165
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/SpringBlade/SpringBlade%20blade-log%E5%AD%98%E5%9C%A8SQL%20%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2572105.html
- https://cloud.tencent.com/developer/article/2396479
- https://blog.csdn.net/yxr520yj/article/details/144958349
