---
title: SpringBoot logging.config 属性存在远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: SpringBoot
published: '2023-12-21 10:44:32'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jfzQTZn97ZBYt8rx2izJ0kNo313wa5HzHBcjSHQpfR7eCSBgKFLQ1Yif9TA9-j8o8zVxQJAI2qBKkOPkFfWqzVePUSYcUDgtwezKhqPdhzv9CQU
references:
- https://tttang.com/archive/1620/
- https://github.com/LandGrey/SpringBootVulExploit
- https://www.hm-zy.cn/?p=98
- https://www.cnblogs.com/shineman-zhang/articles/16753099.html
- https://labs.snyk.io/resources/remote-code-execution-with-spring-boot-3-4-0-properties/
- https://srcincite.io/blog/2024/11/25/remote-code-execution-with-spring-properties.html
- https://juejin.cn/post/7468505344228098048
---

# SpringBoot logging.config 属性存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jfzQTZn97ZBYt8rx2izJ0kNo313wa5HzHBcjSHQpfR7eCSBgKFLQ1Yif9TA9-j8o8zVxQJAI2qBKkOPkFfWqzVePUSYcUDgtwezKhqPdhzv9CQU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：SpringBoot
- **收录日期**：2023-12-21 10:44:32
- **PoC 状态**：Not yet public

## 描述

Actuator是Spring Boot提供的服务监控和管理中间件，当 /env、/restart 端点允许POST方式进行访问，通过修改logging.config 属性的值可能触发远程命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://tttang.com/archive/1620/
- https://github.com/LandGrey/SpringBootVulExploit
- https://www.hm-zy.cn/?p=98
- https://www.cnblogs.com/shineman-zhang/articles/16753099.html
- https://labs.snyk.io/resources/remote-code-execution-with-spring-boot-3-4-0-properties/
- https://srcincite.io/blog/2024/11/25/remote-code-execution-with-spring-properties.html
- https://juejin.cn/post/7468505344228098048
