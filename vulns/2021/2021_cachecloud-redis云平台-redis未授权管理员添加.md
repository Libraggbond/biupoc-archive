---
title: CacheCloud redis云平台 redis未授权管理员添加
cve: ''
severity: 低危
type: 认证绕过/未认证
vendor: redis
product: CacheCloud
published: '2021-12-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TkyA6Cj9gB6GJ3IDCQ3DtI92RjUdBXqHQZ0kJ1WrZwFIUNX-j1aTbxD_5VYKxfgRgUcJ5hu8Za_vpUFr1MaTiPRySJPQ3dYjHiUfq4dD
references:
- https://www.ddpoc.com/DVB-2021-3193.html
---

# CacheCloud redis云平台 redis未授权管理员添加

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TkyA6Cj9gB6GJ3IDCQ3DtI92RjUdBXqHQZ0kJ1WrZwFIUNX-j1aTbxD_5VYKxfgRgUcJ5hu8Za_vpUFr1MaTiPRySJPQ3dYjHiUfq4dD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：CacheCloud
- **收录日期**：2021-12-30
- **PoC 状态**：Not yet public

## 描述

CacheCloud提供一个Redis云管理平台实现多种类型(Redis Standalone、Redis Sentinel、RedisCluster)自动部署、解决Redis实例碎片化现象、提供完善统计、监控、运维功能、减少运维成本和误操作，提高机器的利用率，提供灵活的伸缩性，提供方便的接入客户端。/manage/app/tool/diagnostic/appInstances接口未授权可读取redis信息，随后命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3193.html
