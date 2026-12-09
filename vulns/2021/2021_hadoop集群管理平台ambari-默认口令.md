---
title: Hadoop集群管理平台Ambari-默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Hadoop集群管理平台Ambari
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YWYLg7-q14BAaMyQ6V75Iswt_mgqcFJWc4JZ-6mTFBHlXX93IFiU28022yiW_uF1oNtgsEQ5ROJGtv08lSvcXQnQZWPTkQ
references:
- https://www.ddpoc.com/DVB-2021-59.html
---

# Hadoop集群管理平台Ambari-默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YWYLg7-q14BAaMyQ6V75Iswt_mgqcFJWc4JZ-6mTFBHlXX93IFiU28022yiW_uF1oNtgsEQ5ROJGtv08lSvcXQnQZWPTkQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Hadoop集群管理平台Ambari
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Hadoop 【漏洞描述】Hadoop集群管理平台Ambari的后台地址/api/v1/users/admin默认口令admin:admin，攻击者可非法远程登陆管理平台，并对大数据集群的计算节点进行操作，影响大数据业务的正常进行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-59.html
