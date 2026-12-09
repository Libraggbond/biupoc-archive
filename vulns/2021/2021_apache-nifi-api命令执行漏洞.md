---
title: Apache NiFi Api命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: apache
product: Apache NiFi
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lQ1X9gCd1b-yQT0SzJ17EAPGmY3QsKNf0S6Gpx_1-8ZKx-B5tKEI9RQw5ZKm6P4HapiiRDycZFdYbYJH
references:
- https://www.ddpoc.com/DVB-2021-2237.html
---

# Apache NiFi Api命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lQ1X9gCd1b-yQT0SzJ17EAPGmY3QsKNf0S6Gpx_1-8ZKx-B5tKEI9RQw5ZKm6P4HapiiRDycZFdYbYJH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Apache NiFi
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

Apache NiFi 是一个易于使用、功能强大而且可靠的数据处理和分发系统。Apache NiFi是为数据流设计。它支持高度可配置的指示图的数据路由、转换和系统中介逻辑。目前最新版本Apache NiFiApi存在命令执行漏洞，攻击者可通过该漏洞获取服务器权限。请关注官方网址https://nifi.apache.org/获取修复方案。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2237.html
