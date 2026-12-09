---
title: Apache Hadoop cluster 未授权访问漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: apache
product: Apache Hadoop cluster
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UKUMHOm38axEA3YclzhiW8S6dQmCs2W_6Erpb7ks0ZDw9FzjeUVxu_uHBMhFPQIOBefJN3uLeEq7WTn0rQO38ABuNNGCvQ
references:
- https://gobysec.net/updates#Apache
---

# Apache Hadoop cluster 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UKUMHOm38axEA3YclzhiW8S6dQmCs2W_6Erpb7ks0ZDw9FzjeUVxu_uHBMhFPQIOBefJN3uLeEq7WTn0rQO38ABuNNGCvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Apache Hadoop cluster
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

Hadoop 是一个由 Apache 基金会所开发的分布式系统基础架构。用户可以在不了解分布式底层细节的情况下，开发分布式程序。充分利用集群的威力进行高速运算和存储。负责对资源进行同一管理调度的 ReasourceManager 组件的 UI 管理界面开放在 8080/8088 端口，攻击者无需认证即可访问 /cluster 目录 ，黑客可以操作多个目录下的数据，如进行删除，下载，目录浏览甚至命令执行等操作，产生极大的危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Apache
