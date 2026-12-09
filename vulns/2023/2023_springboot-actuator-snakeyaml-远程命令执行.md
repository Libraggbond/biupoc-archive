---
title: SpringBoot Actuator SnakeYAML 远程命令执行
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: SpringBoot Actuator SnakeYAML
published: '2023-06-12 18:08:37'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zv4J9XD9bAHKUV3asXNgis0abH1j_xsvNGJmJVtqOYOC7U4hgF-JBnMxJsLv2r0Uo1WwdeAbKEQOolHI38oDsq0pY3oWk-a0c8JA
references:
- https://www.anquanke.com/post/id/254629
- https://www.cnblogs.com/hei-zi/p/14282727.html
- https://github.com/LandGrey/SpringBootVulExploit
- https://skewwg.github.io/2021/10/25/java-dai-ma-shen-ji-zhi-spring-cloud-snakeyaml-rce/
- https://www.anquanke.com/post/id/195929
- https://github.com/ttestoo/springboot-actuator-snakeyaml-rce
- https://cn-sec.com/archives/1247060.html
- https://www.cnblogs.com/backlion/p/17167757.html
- https://tttang.com/archive/1620/
---

# SpringBoot Actuator SnakeYAML 远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zv4J9XD9bAHKUV3asXNgis0abH1j_xsvNGJmJVtqOYOC7U4hgF-JBnMxJsLv2r0Uo1WwdeAbKEQOolHI38oDsq0pY3oWk-a0c8JA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：SpringBoot Actuator SnakeYAML
- **收录日期**：2023-06-12 18:08:37
- **PoC 状态**：Not yet public

## 描述

Actuator是Spring Boot提供的服务监控和管理中间件。 Spring Boot <1.5默认配置下，所有端点都可以无权限访问，如果使用Spring Cloud相关组件，通过env和refresh端点发送请求修改spring.cloud.bootstrap.location环境变量，使用yaml逆序执行任意代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/254629
- https://www.cnblogs.com/hei-zi/p/14282727.html
- https://github.com/LandGrey/SpringBootVulExploit
- https://skewwg.github.io/2021/10/25/java-dai-ma-shen-ji-zhi-spring-cloud-snakeyaml-rce/
- https://www.anquanke.com/post/id/195929
- https://github.com/ttestoo/springboot-actuator-snakeyaml-rce
- https://cn-sec.com/archives/1247060.html
- https://www.cnblogs.com/backlion/p/17167757.html
- https://tttang.com/archive/1620/
