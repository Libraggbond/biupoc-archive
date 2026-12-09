---
title: 睿贝外贸ERP /getPictureByType.action 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: ''
published: '2026-11-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DQfbmHgUcyzU0ZooWdsn95C79Mw1_DjYc77t8bQGr2iUFBtbYtmgNgI92csGvf8RwK_F8hA7dsOBXRsT0IleMqt01m4vQ7cpr-GKdfd7ClZDb-7HDuU
references:
- https://gobysec.net/updates#
---

# 睿贝外贸ERP /getPictureByType.action 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DQfbmHgUcyzU0ZooWdsn95C79Mw1_DjYc77t8bQGr2iUFBtbYtmgNgI92csGvf8RwK_F8hA7dsOBXRsT0IleMqt01m4vQ7cpr-GKdfd7ClZDb-7HDuU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **收录日期**：2026-11-12
- **PoC 状态**：Not yet public

## 描述

睿贝外贸ERP是杭州睿贝软件面向外贸企业开发的管理系统，覆盖订单、客户、采购、库存与财务等外贸核心业务环节，常部署于企业与云上环境。其 /getPictureByType.action 接口在按文件名返回文件内容时未对文件名参数做路径校验与目录限制，未认证攻击者可直接传入绝对路径或目录穿越序列，读取服务器上 Web 目录之外的任意文件（如配置文件、数据库数据文件），导致敏感信息泄露，官方已发布修复版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
