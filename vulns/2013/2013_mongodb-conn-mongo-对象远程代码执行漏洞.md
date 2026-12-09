---
title: MongoDB ‘conn’Mongo 对象远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: mongodb
product: mongod
published: '2013-10-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Uc--i-vw7pucEZmbC-sHuXBypJ0kBhX3BU9hFdivywA-7qeIlOe_LTsS_t98vZWq-CADF7N_vjnXjw-IU-zb8I3sYhz-xePbLM_QIlBGoA
references:
- https://www.cnblogs.com/security4399/p/3216380.html
- https://blog.csdn.net/weixin_30802273/article/details/97765733
- https://www.exploit-db.com/exploits/38669
- https://blog.scrt.ch/2013/06/04/mongodb-rce-by-databasespraying/
---

# MongoDB ‘conn’Mongo 对象远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Uc--i-vw7pucEZmbC-sHuXBypJ0kBhX3BU9hFdivywA-7qeIlOe_LTsS_t98vZWq-CADF7N_vjnXjw-IU-zb8I3sYhz-xePbLM_QIlBGoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：mongod
- **收录日期**：2013-10-02
- **PoC 状态**：Not yet public

## 描述

MongoDB是美国MongoDB公司的一套开源的NoSQL数据库。该数据库提供面向集合的存储、动态查询、数据复制及自动故障转移等功能。 MongoDB 2.4.0至2.4.4版本中的scripting/engine_v8.h文件中的find属性中存在拒绝服务漏洞。远程经过授权的攻击者可借助无效的RefDB对象利用该漏洞造成拒绝服务（未初始化指针引用和服务器崩溃）或可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/security4399/p/3216380.html
- https://blog.csdn.net/weixin_30802273/article/details/97765733
- https://www.exploit-db.com/exploits/38669
- https://blog.scrt.ch/2013/06/04/mongodb-rce-by-databasespraying/
