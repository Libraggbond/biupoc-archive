---
title: 友加畅捷管理系统 Service/ms_DBLis 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: 友加畅捷
product: 友加畅捷管理系统Service
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gJ_KppKn_a69QQzXeHVTs6CVVOKU6ZT-OllJKmAvaHXkfQ4GQpZHeY-N17kMveDjcDNESs-vfjcKkJgs4Npr5OP8HSKvZatSjt0HdzsMnGp48dKK-yQI
references:
- https://mrxn.net/jswz/youjiasoft-Service-ms_DBList-data-leak.html
- https://zone.ci/secarticles/wx/475262.html
- https://mrxn.net/tag/%E6%9C%AA%E6%8E%88%E6%9D%83
- https://www.gm7.org/archives/33728
---

# 友加畅捷管理系统 Service/ms_DBLis 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gJ_KppKn_a69QQzXeHVTs6CVVOKU6ZT-OllJKmAvaHXkfQ4GQpZHeY-N17kMveDjcDNESs-vfjcKkJgs4Npr5OP8HSKvZatSjt0HdzsMnGp48dKK-yQI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：友加畅捷管理系统Service
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

友加畅捷管理系统是一款企业管理软件，旨在帮助企业优化运营流程，提高管理效率。Service/ms_DBLis 接口存在未授权访问漏洞，攻击者无需任何认证即可直接访问该接口，从而获取敏感信息。此漏洞可能导致企业内部数据泄露，对企业的运营安全和数据隐私构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-Service-ms_DBList-data-leak.html
- https://zone.ci/secarticles/wx/475262.html
- https://mrxn.net/tag/%E6%9C%AA%E6%8E%88%E6%9D%83
- https://www.gm7.org/archives/33728
