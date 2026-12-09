---
title: 阿里巴巴otter manager分布式数据库同步系统信息泄露及默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: otter manager
published: '2021-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qlw5O3r6Y5wjzyoraRAaxBVe6sSvgJxEYylGwcKZhHPOsw1NC9G3BjGqaf52OthAW2_ow-Bq7Kky6F5WEv9hot15iKk3ShwmYUGdEuqsRSkA-7Q1ZnA2di3uGmswUDMI5Mzv6elAfJ-FSawYPQ
references:
- https://www.ddpoc.com/DVB-2021-2348.html
---

# 阿里巴巴otter manager分布式数据库同步系统信息泄露及默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qlw5O3r6Y5wjzyoraRAaxBVe6sSvgJxEYylGwcKZhHPOsw1NC9G3BjGqaf52OthAW2_ow-Bq7Kky6F5WEv9hot15iKk3ShwmYUGdEuqsRSkA-7Q1ZnA2di3uGmswUDMI5Mzv6elAfJ-FSawYPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：otter manager
- **收录日期**：2021-03-24
- **PoC 状态**：Not yet public

## 描述

阿里巴巴ottermanager分布式数据库同步系统是基于数据库增量日志解析，准实时同步到本机房或异地机房的mysql/oracle数据库，一个分布式数据库同步系统。阿里巴巴ottermanager分布式数据库同步系统存在信息泄露及默认口令，攻击者可利用漏洞获取zookper信息及数据库配置信息等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2348.html
