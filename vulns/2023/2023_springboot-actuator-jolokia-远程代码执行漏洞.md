---
title: SpringBoot Actuator Jolokia 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: spring-boot-actuator-logview_project
product: Spring Boot Actuator
published: '2023-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k7fy1fovdnyBVrDt6-X9HtelblZpbtu8Pq75cN8Bu5-y-f9h-sD0x5SYbK_RQnL1XrREqB5jn5pX2v4_d2KroBInLZlmwVjRcizLdGc5tg
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Spring%20Boot/Spring%20Boot%20Actuator%20jolokia%20%E9%85%8D%E7%BD%AE%E4%B8%8D%E5%BD%93%E5%AF%BC%E8%87%B4%E7%9A%84rce%E6%BC%8F%E6%B4%9E/
- https://forum.90sec.com/t/topic/644
- https://github.com/flowerlake/spring-jolokia-rce
- https://blog.csdn.net/guo15890025019/article/details/129594714
- https://zone.huoxian.cn/d/250-spring-actuatorjolokiarce
- https://github.com/mpgn/Spring-Boot-Actuator-Exploit
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/spring-actuators.html
- https://beaglesecurity.com/blog/vulnerability/spring-boot-actuators-xxe.html
- https://www.veracode.com/blog/research/exploiting-spring-boot-actuators
- https://j1anfen.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/Spring%20Boot%20Actuators%E9%85%8D%E7%BD%AE%E4%B8%8D%E5%BD%93%E5%AF%BC%E8%87%B4RCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
---

# SpringBoot Actuator Jolokia 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k7fy1fovdnyBVrDt6-X9HtelblZpbtu8Pq75cN8Bu5-y-f9h-sD0x5SYbK_RQnL1XrREqB5jn5pX2v4_d2KroBInLZlmwVjRcizLdGc5tg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Spring Boot Actuator
- **收录日期**：2023-08-01
- **PoC 状态**：Not yet public

## 描述

Spring Boot Jolokia 是一个用于管理和监控 Spring Boot 应用程序的开源库。Jolokia（Java + OSGi + JMX + JSON）是一个为Java应用程序提供远程JMX（Java Management Extensions）访问的框架。Spring Boot Jolokia 存在远程代码漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Spring%20Boot/Spring%20Boot%20Actuator%20jolokia%20%E9%85%8D%E7%BD%AE%E4%B8%8D%E5%BD%93%E5%AF%BC%E8%87%B4%E7%9A%84rce%E6%BC%8F%E6%B4%9E/
- https://forum.90sec.com/t/topic/644
- https://github.com/flowerlake/spring-jolokia-rce
- https://blog.csdn.net/guo15890025019/article/details/129594714
- https://zone.huoxian.cn/d/250-spring-actuatorjolokiarce
- https://github.com/mpgn/Spring-Boot-Actuator-Exploit
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/spring-actuators.html
- https://beaglesecurity.com/blog/vulnerability/spring-boot-actuators-xxe.html
- https://www.veracode.com/blog/research/exploiting-spring-boot-actuators
- https://j1anfen.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/Spring%20Boot%20Actuators%E9%85%8D%E7%BD%AE%E4%B8%8D%E5%BD%93%E5%AF%BC%E8%87%B4RCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
