---
title: Flask（Jinja2） 服务端模板注入漏洞
cve: ''
severity: 低危
type: 远程命令执行
vendor: ''
product: Flask
published: '2021-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k4TchS7FxeoNdQF6IznnPErMRGcP88hJ2GnDaPY0w1yRihkp5Smct-zDz-1hdtV0en9DIXHxO-ReVoRPYlMy_E-UF52tuYR0
references:
- https://www.ddpoc.com/DVB-2021-2744.html
---

# Flask（Jinja2） 服务端模板注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k4TchS7FxeoNdQF6IznnPErMRGcP88hJ2GnDaPY0w1yRihkp5Smct-zDz-1hdtV0en9DIXHxO-ReVoRPYlMy_E-UF52tuYR0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程命令执行
- **影响产品**：Flask
- **收录日期**：2021-08-31
- **PoC 状态**：Not yet public

## 描述

Jinja 2是一种面向Python的现代和设计友好的模板语言，它是以Django的模板为模型的Jinja2 是 Flask 框架的一部分。Jinja2会把模板参数提供的相应的值替换了 {{…}} 块Jinja2 模板同样支持控制语句，像在 {%…%} 块中.Jinja2注入可导致命令执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2744.html
