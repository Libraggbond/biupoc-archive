---
title: SpringBoot spring.main.sources 属性存在远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: spring
product: SpringBoot
published: '2023-12-21 10:45:11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-j8DxSgG91Mu14Mj5anj0GZFHM5JsHL59bGt0KMLJK9Koi2SLyGawlhsGyJnEMx91VwlROKs6igKxlXXdmtNilZqO0SF9VcPDPx0BRqZf_dxIcQ1Lw
references:
- https://github.com/LandGrey/SpringBootVulExploit
- https://www.hm-zy.cn/?p=98
- https://r0yanx.com/2021/04/29/Spring-Boot-Vulnerability-Exploit-Check-List/
- https://0xn3va.gitbook.io/cheat-sheets/framework/spring/spring-boot-actuators
- https://github.com/v4resk/red-book/blob/main/web/infrastructures/frameworks/spring/spring-boot-actuators.md
- https://juejin.cn/post/7468505344228098048
- https://devpress.csdn.net/v1/article/detail/144642829
---

# SpringBoot spring.main.sources 属性存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-j8DxSgG91Mu14Mj5anj0GZFHM5JsHL59bGt0KMLJK9Koi2SLyGawlhsGyJnEMx91VwlROKs6igKxlXXdmtNilZqO0SF9VcPDPx0BRqZf_dxIcQ1Lw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：SpringBoot
- **收录日期**：2023-12-21 10:45:11
- **PoC 状态**：Not yet public

## 描述

Actuator是Spring Boot提供的服务监控和管理中间件，当 /env、/restart 端点允许POST方式进行访问，通过修改logging.config 属性的值可能触发远程命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/LandGrey/SpringBootVulExploit
- https://www.hm-zy.cn/?p=98
- https://r0yanx.com/2021/04/29/Spring-Boot-Vulnerability-Exploit-Check-List/
- https://0xn3va.gitbook.io/cheat-sheets/framework/spring/spring-boot-actuators
- https://github.com/v4resk/red-book/blob/main/web/infrastructures/frameworks/spring/spring-boot-actuators.md
- https://juejin.cn/post/7468505344228098048
- https://devpress.csdn.net/v1/article/detail/144642829
