---
title: swagger ui XSS漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: SWAG
published: '2024-01-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EdhX9c0wENkoRB7_tOTV93Yw1Wh2i4_pUL4vNJYMyLwfZUVpsCBGnN9Dj3E
references:
- https://www.ddpoc.com/DVB-2024-5964.html
---

# swagger ui XSS漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EdhX9c0wENkoRB7_tOTV93Yw1Wh2i4_pUL4vNJYMyLwfZUVpsCBGnN9Dj3E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：SWAG
- **收录日期**：2024-01-12
- **PoC 状态**：Not yet public

## 描述

swagger-ui是一个允许 API 交互和可视化的库，Swagger-UI有一个特性它允许您向 API规范提供URL一个yaml或json文件（例如http://swagger-server/swagger-ui.html?url=https://your_api_spec/spec.yaml、http://swagger-server/swagger-ui.html?configUrl=https://your_api_spec/file.json），它将被获取并显示给用户。该漏洞产生的原因是swagger-ui使用了一个过时的库DomPurify（DOMPurify是一个开源的基于DOM的快速XSS净化工具。输入HTML元素，然后通过DOM解析递归元素节点，进行净化，输出安全的HTML。），结合库的特性允许获得由查询参数控制的DOM型XSS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5964.html
