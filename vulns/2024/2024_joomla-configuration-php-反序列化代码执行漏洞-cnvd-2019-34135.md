---
title: joomla /configuration.php 反序列化代码执行漏洞（CNVD-2019-34135）
cve: ''
severity: 高危
type: 代码执行
vendor: joomla
product: joomla
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1aszzDqmzk8UYaiE4SKfrID-N4u6qzbhmpjMMg23KUy4_3OVqd_wf7PB0UdeyOerEAKkyCyPKj4IUUSRaqFsg7NKv1NIR7OIhaUS97vv6ZqAUIg_r5QnQ8-jIsOkqp5ucr7AINhGBW0
references:
- https://gobysec.net/updates#joomla
---

# joomla /configuration.php 反序列化代码执行漏洞（CNVD-2019-34135）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1aszzDqmzk8UYaiE4SKfrID-N4u6qzbhmpjMMg23KUy4_3OVqd_wf7PB0UdeyOerEAKkyCyPKj4IUUSRaqFsg7NKv1NIR7OIhaUS97vv6ZqAUIg_r5QnQ8-jIsOkqp5ucr7AINhGBW0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行
- **影响产品**：joomla
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

Joomla!是一套使用PHP和MySQL开发的开源、跨平台的内容管理系统(CMS)。&nbsp;Joomla! configuration.php文件存在RCE漏洞。攻击者可利用漏洞写入一句话木马，获得服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#joomla
