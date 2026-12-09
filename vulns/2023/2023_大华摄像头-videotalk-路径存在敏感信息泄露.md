---
title: 大华摄像头 /videotalk 路径存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: 大华
product: 大华
published: '2023-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Y4NCpOW6XtZJNHtEk4klnweJ0ee09sf0hedG7P2h3bz-Wz-irg9sWqocyvBF7uuOHOUoJSS1gaSzoTQawE5UmMwOe9no0fCBvZytWj4JOEdPyC_
references: []
---

# 大华摄像头 /videotalk 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Y4NCpOW6XtZJNHtEk4klnweJ0ee09sf0hedG7P2h3bz-Wz-irg9sWqocyvBF7uuOHOUoJSS1gaSzoTQawE5UmMwOe9no0fCBvZytWj4JOEdPyC_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：大华
- **收录日期**：2023-03-21
- **PoC 状态**：Not yet public

## 描述

大华摄像头存在授权问题漏洞，该漏洞在访问HTTP端点/视频通话时，程序没有要求进行身份验证。攻击者可利用该漏洞获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
