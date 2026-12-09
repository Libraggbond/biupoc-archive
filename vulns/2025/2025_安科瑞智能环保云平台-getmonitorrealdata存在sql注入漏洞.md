---
title: 安科瑞智能环保云平台 getmonitorrealdata存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 安科瑞智能环保云平台
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3fGqAo--fzPs6Q9Fqx3nof3o3D02nORMNnTDGslK9EuYvriwCYhKT8DqoI1oWGN3fvuw0uSGJI4EZX4hSq-czj-Oyt0fbx3rg0Rr1W3u-Wtq4KFjO42hAk3LVasDy6K-BQ
references:
- https://ddpoc.com/DVB-2025-9528.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5887.html
- https://cn-sec.com/archives/4221978.html
- https://cn-sec.com/archives/4294684.html
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
---

# 安科瑞智能环保云平台 getmonitorrealdata存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3fGqAo--fzPs6Q9Fqx3nof3o3D02nORMNnTDGslK9EuYvriwCYhKT8DqoI1oWGN3fvuw0uSGJI4EZX4hSq-czj-Oyt0fbx3rg0Rr1W3u-Wtq4KFjO42hAk3LVasDy6K-BQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：安科瑞智能环保云平台
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

安科瑞智能环保云平台 getmonitorrealdata存在SQL注入漏洞，SQL注入是一种常见的 安全漏洞只，攻击者通过向应用程序的输入字段中注入恶意的SQL 语句，从而影响后台数据库的査询、更新或删除操作。该漏洞通常出现在 Web应用程序中，特别是当应用程序没有正确验证和处理用户输入时，攻击者就能执行恶意的SQL语句，获取数据库中的敏感数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9528.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5887.html
- https://cn-sec.com/archives/4221978.html
- https://cn-sec.com/archives/4294684.html
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
