---
title: VMware RabbitMQ 存在弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: vmware
product: RabbitMQ
published: '2023-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cBoScA3U69UqFHWCN-f0oO0qDD-dPw3bSMRGGxRLNa_GvroOln2QH8sj888fDsdWROP9m7GyiEqRnwhcrwkKnw
references:
- https://avd.aliyun.com/product?prod=rabbitmq
- https://avd.aliyun.com/detail?id=AVD-2021-883464
- https://hacktricks.wiki/en/network-services-pentesting/15672-pentesting-rabbitmq-management.html
- https://hackviser.com/tactics/pentesting/services/rabbitmq
- https://www.cnblogs.com/MoZiYa/p/16690225.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0203600
- https://github.com/fengjixuchui/RedTeamer
- https://blog.csdn.net/weixin_63988455/article/details/140921903
---

# VMware RabbitMQ 存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cBoScA3U69UqFHWCN-f0oO0qDD-dPw3bSMRGGxRLNa_GvroOln2QH8sj888fDsdWROP9m7GyiEqRnwhcrwkKnw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：RabbitMQ
- **收录日期**：2023-06-13
- **PoC 状态**：Not yet public

## 描述

RabbitMQ Management 提供用于管理和监视RabbitMQ节点和集群的基于HTTP的API，以及基于浏览器的UI和命令行工具Rabbitmqadmin。RabbitMQ中存在一个默认的管理员账户guest/guest，在RabbitMQ 3.3.0之前允许远程登录。攻击者可以利用该口令登录RabbitMQ Management，接管RabbitMQ系统。攻击者可以利用guest/guest默认账号或弱口令账号登录RabbitMQ Management，接管RabbitMQ系统，造成数据泄漏或者丢失，或者拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/product?prod=rabbitmq
- https://avd.aliyun.com/detail?id=AVD-2021-883464
- https://hacktricks.wiki/en/network-services-pentesting/15672-pentesting-rabbitmq-management.html
- https://hackviser.com/tactics/pentesting/services/rabbitmq
- https://www.cnblogs.com/MoZiYa/p/16690225.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0203600
- https://github.com/fengjixuchui/RedTeamer
- https://blog.csdn.net/weixin_63988455/article/details/140921903
