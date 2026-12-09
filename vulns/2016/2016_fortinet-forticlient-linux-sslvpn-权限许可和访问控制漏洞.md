---
title: Fortinet FortiClient Linux SSLVPN 权限许可和访问控制漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: fortinet
product: Fortinet FortiClient
published: '2016-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jDKDck9m-Pu-gL-4CBLJBEbFRwVk9jtylxuszAuI5PYLg-Y5mHmShbC1VvaCypL7CmWd6Aglq0poJJR5z-o9M89TaT3RNGY0FIMI3E-tymZdofwJMn8dVk7MA9E
references:
- https://stack.chaitin.com/vuldb/detail/4b4ee16d-292b-4f0a-9e83-5115f75fdde9
---

# Fortinet FortiClient Linux SSLVPN 权限许可和访问控制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jDKDck9m-Pu-gL-4CBLJBEbFRwVk9jtylxuszAuI5PYLg-Y5mHmShbC1VvaCypL7CmWd6Aglq0poJJR5z-o9M89TaT3RNGY0FIMI3E-tymZdofwJMn8dVk7MA9E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Fortinet FortiClient
- **收录日期**：2016-01-09
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiClient Linux SSLVPN是美国飞塔（Fortinet）公司的一款基于Linux系统用于连接到飞塔设备的VPN客户端。 Fortinet FortiClient Linux SSLVPN build 2313之前版本中存在安全漏洞。当程序安装在Linux平台上的全局可读且可执行的主目录下时，本地攻击者可借助helper/subroc setuid进程利用该漏洞获取权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/4b4ee16d-292b-4f0a-9e83-5115f75fdde9
