---
title: WordPress plugin StreamWeasels Kick Integration 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: StreamWeasels Kick Integration
published: '2024-10-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YC-lDgtbBxqho3VFytlT9wyXJrDWsO1klD-0lTQXyzijJ-4C6j8cnOdd_JvJhZvY63MW1ZaPCg2XpIWXD_rcKqsuMlD3RX8VDHauJlK0z0BUG5CEPVKKAiGp6PYl
references: []
---

# WordPress plugin StreamWeasels Kick Integration 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YC-lDgtbBxqho3VFytlT9wyXJrDWsO1klD-0lTQXyzijJ-4C6j8cnOdd_JvJhZvY63MW1ZaPCg2XpIWXD_rcKqsuMlD3RX8VDHauJlK0z0BUG5CEPVKKAiGp6PYl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：StreamWeasels Kick Integration
- **收录日期**：2024-10-31
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin StreamWeasels Kick Integration 1.1.1版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户提供的属性的输入清理和输出转义不足。攻击者利用该漏洞可以在页面中注入任意 Web 脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
