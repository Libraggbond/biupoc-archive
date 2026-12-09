---
title: SpringBoot Devtool 默认key 远程代码执行漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: spring
product: Spring Boot Devtool
published: '2023-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2FwPd1VqDdV4gQ5wVjeZFHUFXuIm5QSF-E3w_s1yKjM50xVxpYCB43aB0DBATAqnwJyUwUFducv8fGYeOESRRm1DEIBR9Wq9FSa9eYwrc3Q
references:
- https://avd.aliyun.com/detail?id=AVD-2022-1274835
- https://zone.ci/aliyun/ali_highrisk/11856.html
- https://medium.com/@sherif_ninja/springboot-devtools-insecure-deserialization-analysis-exploit-2c4ac77c285a
- https://novysodope.github.io/2022/05/11/77/
- https://github.com/LandGrey/SpringBootVulExploit
- https://avd.aliyun.com/high-risk/list?page=38
---

# SpringBoot Devtool 默认key 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2FwPd1VqDdV4gQ5wVjeZFHUFXuIm5QSF-E3w_s1yKjM50xVxpYCB43aB0DBATAqnwJyUwUFducv8fGYeOESRRm1DEIBR9Wq9FSa9eYwrc3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Spring Boot Devtool
- **收录日期**：2023-06-13
- **PoC 状态**：Not yet public

## 描述

DevTools 是 Spring Boot 开发中常用的工具，若外界可访问且未修改默认secret key的情况下，攻击者可利用默认key构造恶意请求，发送反序列化数据触发反序列化，从而执行任意代码，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2022-1274835
- https://zone.ci/aliyun/ali_highrisk/11856.html
- https://medium.com/@sherif_ninja/springboot-devtools-insecure-deserialization-analysis-exploit-2c4ac77c285a
- https://novysodope.github.io/2022/05/11/77/
- https://github.com/LandGrey/SpringBootVulExploit
- https://avd.aliyun.com/high-risk/list?page=38
