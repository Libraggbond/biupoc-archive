---
title: Hadoop YARN REST API 未授权访问导致远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Hadoop YARN
published: '2022-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F9DRgBz5g8_OSK2vBzp4qWDqRVUrfw73U6y3bzTXUVUF-T3uI-fNEvblkwSat350cMJDhOwuaktTYs2V4sMdPYQSo5WhW9va_GttQ6I2V8RTLJo4591CgzeuZZQm
references:
- https://stack.chaitin.com/vuldb/detail/b2c5b012-396a-4cfa-aca4-740ccf4036b1
---

# Hadoop YARN REST API 未授权访问导致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F9DRgBz5g8_OSK2vBzp4qWDqRVUrfw73U6y3bzTXUVUF-T3uI-fNEvblkwSat350cMJDhOwuaktTYs2V4sMdPYQSo5WhW9va_GttQ6I2V8RTLJo4591CgzeuZZQm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Hadoop YARN
- **收录日期**：2022-06-15
- **PoC 状态**：Not yet public

## 描述

YARN是hadoop系统上的资源统⼀管理平台，其主要作用是实现集群资源的统⼀管理和调度，可以把MapReduce计算框架作为⼀个应用程序运行在YARN系统之上。YARN提供了默认开放在8088和8090的REST API（默认前者）允许用户直接通过API进行相关的应用创建，任务提交执行等操作，攻击者可通过未授权创建Application从而达到rce的效果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b2c5b012-396a-4cfa-aca4-740ccf4036b1
