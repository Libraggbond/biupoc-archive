---
title: Spring Boot actuator heapdump存在未授权漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: spring-boot-actuator-logview_project
product: Spring Boot actuator
published: '2024-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ukTeMwxH2rvtPGsgyEISWtRzEoEv41KY24msLGsz6W6TDSlv_0plBJ4OCTP6-QafU-zQJIyq7nsulNODuYk2u8ZltpwsEe4JVTkNShI
references: []
---

# Spring Boot actuator heapdump存在未授权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ukTeMwxH2rvtPGsgyEISWtRzEoEv41KY24msLGsz6W6TDSlv_0plBJ4OCTP6-QafU-zQJIyq7nsulNODuYk2u8ZltpwsEe4JVTkNShI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：Spring Boot actuator
- **收录日期**：2024-08-19
- **PoC 状态**：Not yet public

## 描述

Spring Boot 是一个开源的 Java 框架，旨在简化 Spring 应用程序的开发过程。spring bootenv存在未授权访问漏洞，会直接泄露环境变量、内网地址、配置中的用户名等信息；并且存在命令执行漏洞的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
