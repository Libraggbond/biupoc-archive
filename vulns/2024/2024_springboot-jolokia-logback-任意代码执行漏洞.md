---
title: SpringBoot jolokia logback 任意代码执行漏洞
cve: ''
severity: 高危
type: 代码注入
vendor: ''
product: SpringBoot
published: '2024-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mcyeE0tQFQmg3kNW1Jg7_krb99OLzWOEJOO7Pvht-Tn1l_Sfw86h2wNen7gnD3oX9CQj6pQ9bSH73xyT2k2L7kmnTaHjvc2nZhGyUnOn
references:
- https://www.ddpoc.com/DVB-2024-7377.html
---

# SpringBoot jolokia logback 任意代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mcyeE0tQFQmg3kNW1Jg7_krb99OLzWOEJOO7Pvht-Tn1l_Sfw86h2wNen7gnD3oX9CQj6pQ9bSH73xyT2k2L7kmnTaHjvc2nZhGyUnOn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码注入
- **影响产品**：SpringBoot
- **收录日期**：2024-07-02
- **PoC 状态**：Not yet public

## 描述

Jolokia是一款开源产品，用于为JMX（Java Management Extensions）技术提供HTTPAPI接口。其中，该产品提供了一个API，用于调用在服务器上注册的MBean并读/写其属性。JMX技术用于管理和监视设备、应用程序和网络驱动的服务。Spring Boot Actuator如果使用了Jolokia库，url的根目录下会存在''/jolokia''端点。jolokia允许使用http的方式对已注册的MBean进行访问，导致存在任意代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7377.html
