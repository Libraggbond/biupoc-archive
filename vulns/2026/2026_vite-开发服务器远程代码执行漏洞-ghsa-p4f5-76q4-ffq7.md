---
title: Vite 开发服务器远程代码执行漏洞（GHSA-p4f5-76q4-ffq7）
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: ''
published: '2026-11-19 02:40:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/81Px7RAUT59CqyrkjnbNydKVwadryfOLM0vI6JkgUVje0SrxYyDXuKOsa7pAbz6IGDVbvJg6owiM2uKpYAqvvMNh59CC46kk9-ei-LFZd4ITR0XihtYQ8aONEo-6l4OC
references:
- https://stack.chaitin.com/vuldb/detail/5d158268-126c-4470-b775-0a17bda9d73a
---

# Vite 开发服务器远程代码执行漏洞（GHSA-p4f5-76q4-ffq7）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/81Px7RAUT59CqyrkjnbNydKVwadryfOLM0vI6JkgUVje0SrxYyDXuKOsa7pAbz6IGDVbvJg6owiM2uKpYAqvvMNh59CC46kk9-ei-LFZd4ITR0XihtYQ8aONEo-6l4OC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **收录日期**：2026-11-19 02:40:00
- **PoC 状态**：Not yet public

## 描述

Vite 是面向现代前端项目的构建工具与开发服务器，基于原生 ES 模块提供按需编译和热更新，广泛用于 Vue、React 等项目的本地开发、联调与预览。开发服务器常被以 --host 或 server.host 绑定到 0.0.0.0 以便容器内或局域网联调，一旦暴露到互联网即构成未认证远程代码执行风险。2026 年 11 月，长亭安全应急响应中心监测到 Vite 开发服务器远程代码执行风险：攻击者只需向暴露在网络中的开发服务器发送构造的 HTTP 请求，即可读取服务端允许列表之外的文件，并在开发服务器进程内执行任意代码。截至通告发布，官方已发布修复版本，建议使用 Vite 开发服务器的用户尽快排查开发服务器是否通过 --host 或 server.host 暴露到网络，并升级至安全版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5d158268-126c-4470-b775-0a17bda9d73a
